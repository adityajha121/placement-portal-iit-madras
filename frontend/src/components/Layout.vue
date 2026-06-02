<template>
  <div class="container-fluid p-0 vh-100 d-flex flex-column">
    <!-- Top Navbar -->
    <header class="bg-white shadow-sm p-3 d-flex justify-content-between align-items-center z-1">
      <h5 class="m-0 text-primary fw-bold">PPA Platform</h5>
      <div class="d-flex align-items-center gap-3">
        <input type="text" class="form-control form-control-sm" placeholder="Search..." />
        <div class="fw-bold text-capitalize badge bg-primary bg-opacity-10 text-primary px-3 py-2">
          {{ role }} Profile
        </div>
      </div>
    </header>

    <div class="row flex-grow-1 m-0">
      <!-- Dark Sidebar -->
      <div class="col-md-2 bg-dark text-white p-3 d-flex flex-column justify-content-between" style="min-height: calc(100vh - 60px);">
        
        <!-- Navigation Links -->
        <div>
          <div class="mb-4 text-center">
            <h4 class="fw-bold mb-0">PPA</h4>
            <small class="text-muted">Placement Portal</small>
          </div>
          
          <ul class="nav flex-column gap-2">
            <!-- COMMON LINK: Dashboard -->
            <li class="nav-item">
              <router-link :to="`/${role}/dashboard`" class="nav-link text-white d-flex align-items-center">
                <i class="bi bi-speedometer2 me-2"></i> Dashboard
              </router-link>
            </li>

            <!-- ADMIN ONLY LINKS -->
            <template v-if="role === 'admin'">
              <li class="nav-item">
                <router-link to="/admin/companies" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-building me-2"></i> Companies
                </router-link>
              </li>
              <li class="nav-item">
                <router-link to="/admin/drives" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-megaphone me-2"></i> Drive Approvals
                </router-link>
              </li>
              <li class="nav-item">
                <router-link to="/admin/students" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-mortarboard me-2"></i> Student List
                </router-link>
              </li>
            </template>

            <!-- COMPANY ONLY LINKS -->
            <template v-if="role === 'company'">
              <li class="nav-item">
                <router-link to="/company/drives" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-list-task me-2"></i> Manage Drives
                </router-link>
              </li>
              <li class="nav-item">
                <router-link to="/company/drives/create" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-plus-circle me-2"></i> Create Drive
                </router-link>
              </li>
            </template>

            <!-- STUDENT ONLY LINKS -->
            <template v-if="role === 'student'">
              <li class="nav-item">
                <router-link to="/student/interviews" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-calendar-check me-2"></i> My Interviews
                </router-link>
              </li>
              <li class="nav-item">
                <router-link to="/student/profile" class="nav-link text-white d-flex align-items-center">
                  <i class="bi bi-person-bounding-box me-2"></i> My Profile
                </router-link>

              </li>

              <!-- STUDENT ONLY LINKS ke andar daalo -->
<li class="nav-item">
  <router-link to="/student/resume-builder" class="nav-link text-white d-flex align-items-center">
    <i class="bi bi-file-earmark-text me-2"></i> Resume Builder
  </router-link>
</li>
            </template>
          </ul>
        </div>

        <!-- Logout Button at the Bottom -->
        <div class="mt-auto pt-3 border-top border-secondary">
          <button @click="handleLogout" class="btn btn-outline-danger border-0 w-100 d-flex align-items-center justify-content-center">
            <i class="bi bi-box-arrow-right me-2"></i> Logout
          </button>
        </div>

      </div>

      <!-- Main Content Area -->
      <div class="col-md-10 bg-light p-4 overflow-auto">
        <router-view></router-view>
      </div>
    </div>
  </div>


  <FloatingChatbot v-if="role === 'student'" />

</template>

<script setup>
import { useRouter } from 'vue-router';
import FloatingChatbot from './FloatingChatbot.vue'; // <-- YEH ADD KARNA HAI

const props = defineProps({
  role: {
    type: String,
    required: true
  }
});

const router = useRouter();

const handleLogout = () => {
  // Clear everything to avoid role-clash
  localStorage.clear();
  
  // Redirect to login
  router.push('/login');
};
</script>

<style scoped>
.nav-link {
  transition: all 0.2s;
  padding: 10px 15px;
  border-radius: 8px;
}

.nav-link:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.router-link-active {
  background-color: #0d6efd !important; /* Bootstrap primary blue */
  color: white !important;
  font-weight: bold;
}
</style>