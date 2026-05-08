import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  selector: 'app-logo',
  standalone: true,
  imports: [RouterLink],
  template: `
    <a routerLink="/" class="flex items-center gap-2 group" id="app-logo">
      <img src="assets/remy.png" alt="Remy" class="w-10 h-10 object-contain group-hover:scale-110 transition-transform duration-300">
      <span class="text-xl font-bold bg-gradient-to-r from-brand-400 to-brand-300 bg-clip-text text-transparent font-outfit">
        IntelliChef
      </span>
    </a>
  `,
})
export class LogoComponent {}
