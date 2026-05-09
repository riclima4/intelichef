import { Component, inject, OnInit, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { MealPlanService, MealPlan } from '../../core/services/meal-plan.service';
import { AuthService } from '../../core/services/auth.service';
import { MatIconModule } from '@angular/material/icon';
import { RouterLink } from '@angular/router';
import { LogoComponent } from '../../shared/components/logo/logo.component';

@Component({
  selector: 'app-meal-planner',
  standalone: true,
  imports: [CommonModule, FormsModule, MatIconModule, RouterLink, LogoComponent],
  templateUrl: './meal-planner.component.html',
})
export class MealPlannerComponent implements OnInit {
  private mealPlanService = inject(MealPlanService);
  private authService = inject(AuthService);

  mealPlans = this.mealPlanService.mealPlans;
  isLoading = this.mealPlanService.isLoading;
  isSidebarCollapsed = signal(false);

  newPlanTitle = '';
  newPlanStart = '';
  newPlanEnd = '';

  ngOnInit(): void {
    const user = this.authService.user();
    if (user && user.id) {
      // In a real app, user.id might be a string (UUID), but our backend expects int for now
      // Let's assume user.id is numeric or handle the conversion
      this.mealPlanService.fetchMealPlans(Number(user.id) || 1);
    }
  }

  toggleSidebar(): void {
    this.isSidebarCollapsed.update(v => !v);
  }

  async createPlan(): Promise<void> {
    if (!this.newPlanTitle || !this.newPlanStart || !this.newPlanEnd) return;
    
    const user = this.authService.user();
    if (user) {
      await this.mealPlanService.createMealPlan(
        Number(user.id) || 1,
        this.newPlanTitle,
        this.newPlanStart,
        this.newPlanEnd
      );
      this.newPlanTitle = '';
      this.newPlanStart = '';
      this.newPlanEnd = '';
    }
  }
}
