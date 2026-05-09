import { Routes } from '@angular/router';
import { authGuard } from './core/guards/auth.guard';
import { guestGuard } from './core/guards/guest.guard';

export const routes: Routes = [
  {
    path: '',
    redirectTo: 'chat',
    pathMatch: 'full',
  },
  {
    path: 'login',
    canActivate: [guestGuard],
    loadComponent: () =>
      import('./features/auth/login/login.component').then((m) => m.LoginComponent),
  },
  {
    path: 'signup',
    canActivate: [guestGuard],
    loadComponent: () =>
      import('./features/auth/signup/signup.component').then((m) => m.SignupComponent),
  },
  {
    path: 'chat',
    canActivate: [authGuard],
    loadComponent: () =>
      import('./features/chat/chat/chat.component').then((m) => m.ChatComponent),
  },
  {
    path: 'meal-planner',
    canActivate: [authGuard],
    loadComponent: () =>
      import('./features/meal-planner/meal-planner.component').then((m) => m.MealPlannerComponent),
  },
  {
    path: '**',
    redirectTo: 'chat',
  },
];
