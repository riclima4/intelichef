import { Component, input } from '@angular/core';

@Component({
  selector: 'app-card',
  standalone: true,
  template: `
    <div [class]="'bg-surface-800/60 backdrop-blur-xl border border-white/5 rounded-2xl p-8 shadow-2xl ' + customClass()">
      <ng-content></ng-content>
    </div>
  `,
})
export class CardComponent {
  customClass = input<string>('');
}
