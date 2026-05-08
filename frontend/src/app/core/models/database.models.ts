/**
 * Supabase Database Models
 */

export interface Database {
  public: {
    Tables: {
      conversations: {
        Row: Conversation;
        Insert: Omit<Conversation, 'id' | 'created_at' | 'updated_at'>;
        Update: Partial<Omit<Conversation, 'id' | 'created_at' | 'updated_at'>>;
      };
      messages: {
        Row: Message;
        Insert: Omit<Message, 'id' | 'created_at'>;
        Update: Partial<Omit<Message, 'id' | 'created_at'>>;
      };
    };
  };
}

export interface Conversation {
  id: string;
  user_id: string;
  title: string;
  created_at: string;
  updated_at: string;
}

export interface Message {
  id: string;
  conversation_id: string;
  role: 'user' | 'assistant';
  content: string;
  metadata?: any;
  created_at: string;
}

/**
 * Frontend-specific types (extending or simplifying DB models)
 */
export type ChatRole = 'user' | 'assistant';

export interface ChatMessage extends Message {
  // Add any frontend-only helper properties here
}

export interface ChatConversation extends Conversation {
  // Add any frontend-only helper properties here
  lastMessage?: string;
}
