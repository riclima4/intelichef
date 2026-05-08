import { inject } from '@angular/core';
import { Router, CanActivateFn } from '@angular/router';
import { AuthService } from '../services/auth.service';
import { map, filter } from 'rxjs';
import { toObservable } from '@angular/core/rxjs-interop';

export const authGuard: CanActivateFn = () => {
  const authService = inject(AuthService);
  const router = inject(Router);

  return toObservable(authService.isReady).pipe(
    filter(ready => ready), // Wait until session check is done
    map(() => {
      if (authService.isAuthenticated()) {
        return true;
      } else {
        router.navigate(['/login']);
        return false;
      }
    })
  );
};
