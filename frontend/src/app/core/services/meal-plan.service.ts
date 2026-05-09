import { Injectable, inject, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';
import { firstValueFrom } from 'rxjs';

export interface MealPlanRecipe {
  id: number;
  recipe_id: number;
  day: string;
  meal_type: string;
}

export interface MealPlan {
  id: number;
  title: string;
  start_date: string;
  end_date: string;
  meals: MealPlanRecipe[];
}

@Injectable({
  providedIn: 'root'
})
export class MealPlanService {
  private http = inject(HttpClient);
  private apiUrl = `${environment.apiBaseUrl}/meal-plans`;

  mealPlans = signal<MealPlan[]>([]);
  isLoading = signal(false);

  async fetchMealPlans(userId: number): Promise<void> {
    this.isLoading.set(true);
    try {
      const plans = await firstValueFrom(
        this.http.get<MealPlan[]>(this.apiUrl, { params: { user_id: userId } })
      );
      this.mealPlans.set(plans);
    } catch (error) {
      console.error('Error fetching meal plans:', error);
    } finally {
      this.isLoading.set(false);
    }
  }

  async createMealPlan(userId: number, title: string, startDate: string, endDate: string): Promise<MealPlan | null> {
    this.isLoading.set(true);
    try {
      const plan = await firstValueFrom(
        this.http.post<MealPlan>(this.apiUrl, { title, start_date: startDate, end_date: endDate }, { params: { user_id: userId } })
      );
      this.mealPlans.update(plans => [...plans, plan]);
      return plan;
    } catch (error) {
      console.error('Error creating meal plan:', error);
      return null;
    } finally {
      this.isLoading.set(false);
    }
  }
}
