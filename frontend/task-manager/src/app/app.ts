import { Component, OnInit } from '@angular/core';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule, HttpClientModule],
  template: `
    <div style="padding: 20px; font-family: Arial;">
      <h2>Task List</h2>
      
      <input [(ngModel)]="newTaskTitle" placeholder="Nuovo task..." />
      <button (click)="addTask()">Aggiungi</button>

      <ul>
  <li *ngFor="let t of tasks">
    <!-- Visualizza se è completato o meno -->
    <input type="checkbox" [checked]="t.completed" disabled> 
    
    <!-- Se t.completed è true, barra il testo -->
    <span [style.text-decoration]="t.completed ? 'line-through' : 'none'">
      {{ t.title }}
    </span>

    <button (click)="deleteTask(t.id)">Elimina</button>
  </li>
</ul>
  `
})
export class App implements OnInit {
  tasks: any[] = [];
  newTaskTitle: string = '';
  apiUrl = 'https://psychic-disco-5gv6jpjq6wv927j47-5000.app.github.dev/tasks';

  constructor(private http: HttpClient) {}

  ngOnInit() {
    this.fetchTasks();
  }

  fetchTasks() {
    this.http.get<any[]>(this.apiUrl).subscribe(res => this.tasks = res);
  }

  addTask() {
    if (!this.newTaskTitle) return;
    this.http.post(this.apiUrl, { title: this.newTaskTitle }).subscribe(() => {
      this.newTaskTitle = '';
      this.fetchTasks();
    });
  }

  deleteTask(id: number) {
    this.http.delete(`${this.apiUrl}/${id}`).subscribe(() => this.fetchTasks());
  }
}