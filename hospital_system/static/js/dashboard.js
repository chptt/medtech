import { Card } from './components/Card.js';

document.addEventListener('DOMContentLoaded', () => {
  const dashboard = document.getElementById('dashboard');

  const cards = [
    { icon: '📅', label: 'View Appointments', link: '/appointments/list/' },
    { icon: '➕', label: 'Create Appointment', link: '/appointments/create/' },
    { icon: '👤', label: 'Add Patient', link: '/patients/add/' },
  ];

  cards.forEach(c => dashboard.appendChild(Card(c)));
});
