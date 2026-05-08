import { Injectable, signal, computed } from '@angular/core';
import { createClient, SupabaseClient, User, Session } from '@supabase/supabase-js';
import { environment } from '../../../environments/environment';

@Injectable({
  providedIn: 'root',
})
export class AuthService {
  private supabase: SupabaseClient;
  private currentSession = signal<Session | null>(null);
  private ready = signal<boolean>(false);

  /**
   * Computed user signal derived from the current session.
   */
  readonly user = computed(() => this.currentSession()?.user ?? null);

  /**
   * Boolean signal to check if the user is authenticated.
   */
  readonly isAuthenticated = computed(() => !!this.currentSession());

  /**
   * Signal to check if the initial session load is complete.
   */
  readonly isReady = this.ready.asReadonly();

  constructor() {
    this.supabase = createClient(environment.supabaseUrl, environment.supabaseKey);

    // Initialize session from storage
    this.supabase.auth.getSession().then(({ data: { session } }) => {
      this.currentSession.set(session);
      this.ready.set(true);
    });

    // Listen for auth changes (login, logout, token refresh)
    this.supabase.auth.onAuthStateChange((_event, session) => {
      this.currentSession.set(session);
    });
  }

  /**
   * Signs up a new user with email and password.
   */
  async signUp(email: string, password: string, name: string) {
    const { data, error } = await this.supabase.auth.signUp({
      email,
      password,
      options: {
        data: {
          full_name: name,
        },
      },
    });

    if (error) throw error;
    return data;
  }

  /**
   * Signs in an existing user.
   */
  async signIn(email: string, password: string) {
    const { data, error } = await this.supabase.auth.signInWithPassword({
      email,
      password,
    });

    if (error) throw error;
    return data;
  }

  /**
   * Signs out the current user.
   */
  async signOut() {
    const { error } = await this.supabase.auth.signOut();
    if (error) throw error;
  }

  /**
   * Get the underlying Supabase client if needed for other services.
   */
  get client(): SupabaseClient {
    return this.supabase;
  }
}
