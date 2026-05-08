import { Component, inject } from '@angular/core';
import { Router, RouterLink } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { LogoComponent } from '../../../shared/components/logo/logo.component';
import { AuthService } from '../../../core/services/auth.service';

@Component({
  selector: 'app-signup',
  standalone: true,
  imports: [RouterLink, FormsModule, LogoComponent],
  templateUrl: './signup.component.html',
})
export class SignupComponent {
  private authService = inject(AuthService);
  private router = inject(Router);

  name = '';
  email = '';
  password = '';
  confirmPassword = '';
  isLoading = false;
  errorMessage = '';

  async onSubmit(): Promise<void> {
    if (this.password !== this.confirmPassword) {
      this.errorMessage = 'Passwords do not match.';
      return;
    }

    if (!this.email || !this.password || !this.name) {
      this.errorMessage = 'All fields are required.';
      return;
    }

    this.isLoading = true;
    this.errorMessage = '';

    try {
      await this.authService.signUp(this.email, this.password, this.name);
      
      // Supabase by default requires email confirmation. 
      // For UX, we tell them to check their email or navigate if confirmed.
      this.router.navigate(['/chat']); 
    } catch (error: any) {
      console.error('Signup error:', error);
      this.errorMessage = error.message || 'Signup failed. Please try again.';
    } finally {
      this.isLoading = false;
    }
  }
}
