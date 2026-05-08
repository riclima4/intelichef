import { Injectable, signal, computed, inject, effect } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { SupabaseClient } from '@supabase/supabase-js';
import { firstValueFrom } from 'rxjs';
import { AuthService } from './auth.service';
import { Conversation, Message } from '../models/database.models';
import { environment } from '../../../environments/environment';

export type ChatMessage = Message;

@Injectable({
  providedIn: 'root',
})
export class ChatService {
  private authService = inject(AuthService);
  private http = inject(HttpClient);
  private supabase: SupabaseClient;

  // State signals
  private conversationsList = signal<(Conversation & { lastMessage?: string })[]>([]);
  private activeMessagesList = signal<ChatMessage[]>([]);
  private activeConversationId = signal<string | null>(null);
  private loading = signal<boolean>(false);

  // Readonly exposures
  readonly conversations = this.conversationsList.asReadonly();
  readonly activeId = this.activeConversationId.asReadonly();
  readonly activeMessages = this.activeMessagesList.asReadonly();
  readonly isLoading = this.loading.asReadonly();

  constructor() {
    this.supabase = this.authService.client;

    // Automatically load conversations when authenticated
    effect(() => {
      if (this.authService.isAuthenticated()) {
        this.loadConversations();
      } else {
        this.resetState();
      }
    });

    // Automatically load messages when active conversation changes
    effect(() => {
      const id = this.activeConversationId();
      if (id) {
        this.loadMessages(id);
      }
    });
  }

  async loadConversations() {
    try {
      const { data, error } = await this.supabase
        .from('conversations')
        .select(`
          *,
          messages (
            content,
            created_at
          )
        `)
        .order('updated_at', { ascending: false });

      if (error) throw error;

      const mapped = (data || []).map((conv: any) => {
        const lastMsg = conv.messages && conv.messages.length > 0 
          ? conv.messages[conv.messages.length - 1].content 
          : undefined;
        return { ...conv, lastMessage: lastMsg };
      });

      this.conversationsList.set(mapped);

      // Do not auto-set active if it's already set or list is empty
      if (mapped.length > 0 && !this.activeConversationId()) {
        this.activeConversationId.set(mapped[0].id);
      } else if (mapped.length === 0) {
        this.activeConversationId.set(null);
      }
    } catch (error) {
      console.error('Error loading conversations:', error);
    }
  }

  async loadMessages(conversationId: string) {
    try {
      const { data, error } = await this.supabase
        .from('messages')
        .select('*')
        .eq('conversation_id', conversationId)
        .order('created_at', { ascending: true });

      if (error) throw error;
      this.activeMessagesList.set(data || []);
    } catch (error) {
      console.error('Error loading messages:', error);
    }
  }

  setActiveConversation(id: string): void {
    this.activeConversationId.set(id);
  }

  async createNewConversation(title: string = 'New Conversation') {
    try {
      const user = this.authService.user();
      if (!user) return;

      const { data, error } = await this.supabase
        .from('conversations')
        .insert({
          user_id: user.id,
          title: title
        })
        .select()
        .single();

      if (error) throw error;

      this.conversationsList.update(list => [data, ...list]);
      this.activeConversationId.set(data.id);
      return data;
    } catch (error) {
      console.error('Error creating conversation:', error);
      return null;
    }
  }

  async deleteConversation(id: string) {
    try {
      const { error } = await this.supabase
        .from('conversations')
        .delete()
        .eq('id', id);

      if (error) throw error;

      this.conversationsList.update(list => list.filter(c => c.id !== id));
      
      // If we deleted the active conversation, switch to the next available or null
      if (this.activeConversationId() === id) {
        const remaining = this.conversationsList();
        this.activeConversationId.set(remaining.length > 0 ? remaining[0].id : null);
      }
    } catch (error) {
      console.error('Error deleting conversation:', error);
    }
  }

  async sendMessage(content: string) {
    const conversationId = this.activeConversationId();
    if (!conversationId) return;

    this.loading.set(true);

    try {
      // 1. Save user message to Supabase
      const { data: userMsg, error: userError } = await this.supabase
        .from('messages')
        .insert({
          conversation_id: conversationId,
          role: 'user',
          content: content
        })
        .select()
        .single();

      if (userError) throw userError;

      // Optimistic UI update
      this.activeMessagesList.update(msgs => [...msgs, userMsg]);
      
      // If it's the first message, update the conversation title
      if (this.activeMessagesList().length === 1) {
        this.updateConversationTitle(conversationId, content);
      }
      
      this.updateConversationPreview(conversationId, content);

      // 2. Call FastAPI Backend for AI response
      const history = this.activeMessagesList().map(m => ({
        role: m.role,
        content: m.content
      }));

      const response: any = await firstValueFrom(
        this.http.post(`${environment.apiBaseUrl}/chat`, {
          message: content,
          history: history,
          conversation_id: conversationId
        })
      );

      // 3. Save AI response to Supabase
      const { data: aiMsg, error: aiError } = await this.supabase
        .from('messages')
        .insert({
          conversation_id: conversationId,
          role: 'assistant',
          content: response.content,
          metadata: response.recipe // Save structured recipe data
        })
        .select()
        .single();

      if (aiError) throw aiError;

      // Update UI with real AI message
      this.activeMessagesList.update(msgs => [...msgs, aiMsg]);
      this.updateConversationPreview(conversationId, response.content);

    } catch (error) {
      console.error('Error in chat flow:', error);
    } finally {
      this.loading.set(false);
    }
  }

  private updateConversationPreview(id: string, lastMessage: string) {
    this.conversationsList.update(list => 
      list.map(c => c.id === id 
        ? { ...c, lastMessage, updated_at: new Date().toISOString() } 
        : c
      ).sort((a, b) => new Date(b.updated_at).getTime() - new Date(a.updated_at).getTime())
    );
  }

  private async updateConversationTitle(id: string, message: string) {
    try {
      // Use the first 40 chars of the message as the title
      const newTitle = message.length > 40 ? message.substring(0, 37) + '...' : message;
      
      const { error } = await this.supabase
        .from('conversations')
        .update({ title: newTitle })
        .eq('id', id);

      if (error) throw error;

      this.conversationsList.update(list => 
        list.map(c => c.id === id ? { ...c, title: newTitle } : c)
      );
    } catch (error) {
      console.error('Error updating title:', error);
    }
  }

  private resetState() {
    this.conversationsList.set([]);
    this.activeMessagesList.set([]);
    this.activeConversationId.set(null);
  }

  clearMessages(): void {
    this.activeMessagesList.set([]);
  }
}
