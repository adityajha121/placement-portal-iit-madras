<template>
  <div class="container-fluid py-4">
    <!-- Header Section -->
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h3 class="fw-bold mb-1">Company Dashboard</h3>
        <p class="text-muted mb-0">
          Welcome back, <span class="fw-bold text-dark">{{ companyDetails.name || 'Company' }}</span>!
        </p>
      </div>
      <!-- Simple status display -->
      <div v-if="companyDetails.status === 'Approved'" class="badge bg-success bg-opacity-10 text-success p-2 fs-6">
        <i class="bi bi-patch-check-fill me-1"></i> Verified
      </div>
      <div v-else class="badge bg-warning bg-opacity-10 text-warning p-2 fs-6">
        <i class="bi bi-hourglass-split me-1"></i> Pending Approval
      </div>
    </div>

    <!-- Top Stats Cards -->
    <div class="row mb-4">
      <div class="col-md-3" v-for="(val, label) in statCards" :key="label">
        <div class="card border-0 shadow-sm rounded-3 h-100">
          <div class="card-body">
            <p class="text-muted mb-1 small text-capitalize">{{ label.replace(/([A-Z])/g, ' $1') }}</p>
            <h3 class="fw-bold mb-2">{{ val }}</h3>
            <small class="text-success"><i class="bi bi-graph-up"></i> Updated just now</small>
          </div>
        </div>
      </div>
    </div>

    <!-- Recent Drives Table -->
    <div class="row">
      <div class="col-md-12 mb-4">
        <div class="card border-0 shadow-sm rounded-4 overflow-hidden">
          <div class="card-body p-4">
            <div class="d-flex justify-content-between align-items-center mb-3">
              <h6 class="fw-bold m-0">Recent Recruitment Drives</h6>
              <router-link to="/company/drives" class="btn btn-sm btn-light border small">View All</router-link>
            </div>
            
            <div class="table-responsive">
              <table class="table table-hover align-middle">
                <thead class="text-muted small border-bottom">
                  <tr>
                    <th>Drive Title</th>
                    <th>Applicants</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-if="drives.length === 0">
                    <td colspan="3" class="text-center text-muted py-5">No recruitment drives created yet.</td>
                  </tr>
                  <tr v-for="drive in drives" :key="drive.id">
                    <td class="fw-medium">{{ drive.job_title }}</td>
                    <td>
                      <span class="badge bg-light text-dark border">{{ drive.total_applicants }}</span>
                    </td>
                    <td>
                      <span :class="getStatusBadgeClass(drive.status)">
                        {{ drive.status }}
                      </span>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { useRouter } from 'vue-router'; // Redirect ke liye router add kiya

const router = useRouter();

const companyDetails = ref({
  name: '',
  hr_contact: '',
  status: 'Pending'
});

const drives = ref([]);

// Simple Stats logic
const stats = ref({
  totalDrives: 0,
  totalApplicants: 0,
  shortlisted: 0,
  selected: 0
});

// For easier looping in template
const statCards = computed(() => ({
  totalDrives: stats.value.totalDrives,
  totalApplicants: stats.value.totalApplicants,
  shortlisted: stats.value.shortlisted,
  selected: stats.value.selected
}));

const getStatusBadgeClass = (status) => {
  const base = 'badge px-2 py-1 ';
  if (status === 'Approved') return base + 'bg-success bg-opacity-10 text-success';
  if (status === 'Pending') return base + 'bg-warning bg-opacity-10 text-warning';
  if (status === 'Closed') return base + 'bg-secondary bg-opacity-10 text-secondary';
  return base + 'bg-primary bg-opacity-10 text-primary';
};

const fetchCompanyDashboard = async () => {
  try {
    // ✅ MAIN FIX: 'company_id' hata kar 'user_id' kiya aur default '1' nikaal diya
    const companyId = localStorage.getItem('user_id');

    // Agar LocalStorage mein ID nahi mili toh wapas login page bhej do
    if (!companyId) {
      alert("Session expired or missing ID. Please login again.");
      router.push('/login');
      return;
    }

    // Ab api bilkul current logged-in company ki id ke saath hit hogi
    const response = await api.get(`/api/company/dashboard/${companyId}`);

    companyDetails.value = response.data.company_details;
    drives.value = response.data.drives;

    // Stats update
    stats.value.totalDrives = drives.value.length;
    stats.value.totalApplicants = drives.value.reduce((sum, drive) => sum + drive.total_applicants, 0);
    
    // College project ke liye mock stats
    stats.value.shortlisted = Math.floor(stats.value.totalApplicants * 0.3);
    stats.value.selected = Math.floor(stats.value.totalApplicants * 0.1);

  } catch (error) {
    console.error("Dashboard Fetch Error:", error);
    alert("Could not load dashboard data. Check if backend is running.");
  }
};

onMounted(() => {
  fetchCompanyDashboard();
});
</script>

<style scoped>
.card {
  transition: transform 0.2s;
}
.card:hover {
  transform: translateY(-3px);
}
</style>