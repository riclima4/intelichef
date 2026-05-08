import { inject } from '@angular/core';
import { Router } from '@angular/router';
import { AuthService } from '../services/auth.service';
import { map, filter } from 'rxjs/operators';
import { toObservable } from '@angular/core/rxjs-interop';

export const guestGuard = () => {
  const authService = inject(AuthService);
  const router = inject(Router);

  // Wait for auth to be ready
  return toObservable(authService.isReady).pipe(
    filter(ready => !!ready),
    map(() => {
      const user = authService.user();
      if (user) {
        // If logged in, redirect to home
        router.navigate(['/chat']);
        return false;
      }
      // If not logged in, allow access to login/signup
      return true;
    })
  );
};
