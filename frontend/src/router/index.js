import { createRouter, createWebHistory } from 'vue-router'
import Layout from '../components/Layout.vue'

// Auth Views
import Login from '../views/Auth/Login.vue'
import Register from '../views/Auth/Register.vue'

// Admin Views
import AdminDashboard from '../views/Admin/Dashboard.vue'
import AdminCompanies from '../views/Admin/Companies.vue'
import AdminDrives from '../views/Admin/AdminDrives.vue'       // 'Admin' prefix add kiya
import AdminStudents from '../views/Admin/AdminStudents.vue'   // Missing Import Fixed

// Company Views
import CompanyDashboard from '../views/Company/Dashboard.vue'
import CreateDrive from '../views/Company/CreateDrive.vue'
import ManageDrives from '../views/Company/ManageDrives.vue'
import DriveApplications from '../views/Company/DriveApplications.vue'
import CompanyChat from '../views/Company/CompanyChat.vue'

// Student Views
import StudentDashboard from '../views/Student/Dashboard.vue'
import StudentProfile from '../views/Student/StudentProfile.vue'
import MyInterviews from '../views/Student/MyInterviews.vue'
import StudentChat from '../views/Student/StudentChat.vue'
import ResumeBuilder from '../views/Student/ResumeBuilder.vue' // Upar import karo
const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login },
  { path: '/register', component: Register },

  // --- ADMIN ROUTES ---
  {
    path: '/admin',
    component: Layout,
    props: { role: 'admin' },
    children: [
      { path: 'dashboard', component: AdminDashboard },
      { path: 'companies', component: AdminCompanies },
      { path: 'drives', component: AdminDrives },
      { path: 'students', component: AdminStudents }
    ]
  },

  // --- COMPANY ROUTES ---
  {
    path: '/company',
    component: Layout,
    props: { role: 'company' },
    children: [
      { path: 'dashboard', component: CompanyDashboard },
      { path: 'drives/create', component: CreateDrive },
      { path: 'drives', component: ManageDrives },
      { path: 'drives/:id/applications', component: DriveApplications },
      { path: 'chat/:appId', component: CompanyChat }
      // { path: 'chat/:appId', component: CompanyChat } 
    ]
  },

  // --- STUDENT ROUTES ---
  {
    path: '/student',
    component: Layout,
    props: { role: 'student' },
    children: [
      { path: 'dashboard', component: StudentDashboard },
      { path: 'profile', component: StudentProfile },
{ path: 'interviews', component: MyInterviews },
{ path: 'chat/:appId', component: StudentChat },
{ path: 'resume-builder', component: ResumeBuilder }
      // Agle steps mein yahan AvailableDrives aur MyApplications add karenge
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router