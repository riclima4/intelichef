import { Component, inject, signal, ViewChild, ElementRef, AfterViewChecked, effect } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { ChatService, ChatMessage } from '../../../core/services/chat.service';
import { AuthService } from '../../../core/services/auth.service';
import { LogoComponent } from '../../../shared/components/logo/logo.component';
import { MatIconModule } from '@angular/material/icon';
import { LottieComponent, AnimationOptions } from 'ngx-lottie';
import { ThemeService } from '../../../core/services/theme.service';

@Component({
  selector: 'app-chat',
  standalone: true,
  imports: [FormsModule, LogoComponent, MatIconModule, LottieComponent, RouterLink],
  templateUrl: './chat.component.html',
})
export class ChatComponent implements AfterViewChecked {
  private chatService = inject(ChatService);
  private authService = inject(AuthService);
  private themeService = inject(ThemeService);
  private router = inject(Router);

  @ViewChild('messagesContainer') messagesContainer!: ElementRef;

  messages = this.chatService.activeMessages;
  conversations = this.chatService.conversations;
  activeId = this.chatService.activeId;
  userName = this.authService.user;
  isLoading = this.chatService.isLoading;
  currentTheme = this.themeService.currentTheme;
  inputMessage = '';
  isSidebarCollapsed = signal(false);
  private shouldScroll = false;

  constructor() {
    // Scroll to bottom when messages change
    effect(() => {
      if (this.messages().length > 0) {
        this.shouldScroll = true;
      }
    });
  }

  lottieOptions: AnimationOptions = {
    path: 'assets/Prepare Food.json',
  };

  readonly suggestions = signal([
    '🥗 What can I make with chicken and broccoli?',
    '🍝 Quick pasta recipe under 20 minutes',
    '🎂 Healthy dessert ideas',
    '🌮 Meal plan for the week',
  ]);

  selectConversation(id: string): void {
    this.chatService.setActiveConversation(id);
    this.shouldScroll = true;
  }

  async createNewChat(): Promise<void> {
    await this.chatService.createNewConversation();
    this.shouldScroll = true;
  }

  async deleteConversation(event: Event, id: string): Promise<void> {
    event.stopPropagation();
    if (confirm('Are you sure you want to delete this conversation?')) {
      await this.chatService.deleteConversation(id);
    }
  }

  sendMessage(): void {
    const content = this.inputMessage.trim();
    if (!content) return;

    this.inputMessage = '';
    this.shouldScroll = true;
    this.chatService.sendMessage(content);
  }

  useSuggestion(suggestion: string): void {
    this.chatService.sendMessage(suggestion);
    this.shouldScroll = true;
  }

  toggleSidebar(): void {
    this.isSidebarCollapsed.update(v => !v);
  }

  toggleTheme(): void {
    this.themeService.toggleTheme();
  }

  async logout(): Promise<void> {
    try {
      await this.authService.signOut();
      this.chatService.clearMessages();
      this.router.navigate(['/login']);
    } catch (error) {
      console.error('Logout error:', error);
    }
  }

  ngAfterViewChecked(): void {
    if (this.shouldScroll) {
      this.scrollToBottom();
      this.shouldScroll = false;
    }
  }

  private scrollToBottom(): void {
    try {
      const el = this.messagesContainer?.nativeElement;
      if (el) el.scrollTop = el.scrollHeight;
    } catch (_) {}
  }
}
