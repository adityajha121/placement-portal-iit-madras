<template>
  <div class="container-fluid py-4">
    <!-- Header -->
    <div class="mb-4">
      <h3 class="fw-bold mb-1 text-primary">Student Dashboard</h3>
      <p class="text-muted mb-0">Welcome back! Tracking your placement journey made easy.</p>
    </div>

    <!-- Top Stats Cards -->
    <div class="row mb-4">
      <div class="col-md-3" v-for="(val, label) in statsList" :key="label">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-body">
            <p class="text-muted mb-1 small text-capitalize">{{ label }}</p>
            <h3 class="fw-bold mb-0" :class="label === 'offers' ? 'text-success' : 'text-dark'">{{ val }}</h3>
          </div>
        </div>
      </div>
    </div>

    <!-- Available Drives Section -->
    <div class="mb-4">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h6 class="fw-bold m-0"><i class="bi bi-briefcase me-2"></i>Available Placement Drives</h6>
      </div>
      
      <div class="row" v-if="drives.length > 0">
        <div class="col-md-4 mb-3" v-for="drive in drives" :key="drive.id">
          <div class="card border-0 shadow-sm rounded-4 h-100 transition-hover">
            <div class="card-body d-flex flex-column">
              <div class="d-flex justify-content-between align-items-start mb-2">
                <h6 class="fw-bold mb-0">{{ drive.job_title }}</h6>
                <span v-if="drive.is_eligible" class="badge bg-success bg-opacity-10 text-success small">Eligible</span>
                <span v-else class="badge bg-danger bg-opacity-10 text-danger small">Not Eligible</span>
              </div>
              <p class="text-muted small mb-2"><i class="bi bi-building me-1"></i> {{ drive.company_name }}</p>
              <p class="small text-muted text-truncate mb-3">{{ drive.description }}</p>
              
              <div class="d-flex justify-content-between align-items-center mt-auto">
                <small class="text-muted"><i class="bi bi-calendar-event me-1"></i> {{ drive.deadline }}</small>
                <button 
                  class="btn btn-sm px-3 shadow-sm" 
                  :class="drive.is_eligible ? 'btn-primary' : 'btn-secondary disabled'"
                  @click="applyForDrive(drive.id)"
                  :disabled="!drive.is_eligible || isApplying === drive.id"
                >
                  <span v-if="isApplying === drive.id" class="spinner-border spinner-border-sm"></span>
                  <span v-else>Apply Now</span>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div v-else class="text-muted bg-white p-5 rounded-4 shadow-sm text-center border border-dashed">
        <i class="bi bi-inbox fs-2 mb-2 d-block"></i>
        No active placement drives available right now.
      </div>
    </div>

    <!-- My Applications Table Section -->
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden">
      <div class="card-body p-4">
        <h6 class="fw-bold mb-3">My Application Status</h6>
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="bg-light text-muted small text-uppercase">
              <tr>
                <th class="ps-4">Job Role</th>
                <th>Company</th>
                <th>Status</th>
                <th>Applied Date</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="applications.length === 0">
                <td colspan="5" class="text-center text-muted py-5">You haven't applied to any drives yet.</td>
              </tr>
              <tr v-for="app in applications" :key="app.application_id">
                <td class="ps-4 fw-bold text-dark">{{ app.job_title }}</td>
                <td>{{ app.company_name }}</td>
                <td>
                  <span :class="getStatusBadgeClass(app.status)">
                    {{ app.status }}
                  </span>
                </td>
                <td class="text-muted small">{{ app.application_date }}</td>
                <td class="text-end pe-4">
                  <!-- CHAT BUTTON -->
                  <router-link 
                    v-if="app.status === 'Shortlisted' || app.status === 'Selected'" 
                    :to="`/student/chat/${app.application_id}`" 
                    class="btn btn-sm btn-primary px-3 shadow-sm"
                  >
                    <i class="bi bi-chat-dots me-1"></i> Chat
                  </router-link>
                  <span v-else class="text-muted small fst-italic">No actions yet</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { useRouter } from 'vue-router'; // ✅ Router import kiya

const router = useRouter(); // ✅ Router initialize kiya

const drives = ref([]);
const applications = ref([]);
const isApplying = ref(null);
const stats = ref({ applied: 0, shortlisted: 0, interviews: 0, offers: 0 });

const statsList = computed(() => ({
  applied: stats.value.applied,
  shortlisted: stats.value.shortlisted,
  interviews: stats.value.interviews,
  offers: stats.value.offers
}));

const getStatusBadgeClass = (status) => {
  const base = 'badge rounded-pill px-3 py-2 ';
  if (status === 'Shortlisted') return base + 'bg-info bg-opacity-10 text-info';
  if (status === 'Selected') return base + 'bg-success bg-opacity-10 text-success';
  if (status === 'Rejected') return base + 'bg-danger bg-opacity-10 text-danger';
  return base + 'bg-primary bg-opacity-10 text-primary';
};

const fetchDashboardData = async () => {
  try {
    // ✅ FIX: 'student_id' ki jagah 'user_id' dhoondho aur default 1 hata diya
    const studentId = localStorage.getItem('user_id');

    if (!studentId) {
      alert("Session expired. Please login again.");
      router.push('/login');
      return;
    }

    // Fetching data from the new No-Auth endpoints
    const [drivesRes, appsRes, interviewsRes] = await Promise.all([
      api.get(`/api/student/drives/${studentId}`),
      api.get(`/api/student/applications/${studentId}`),
      api.get(`/api/student/interviews/${studentId}`)
    ]);

    drives.value = drivesRes.data;
    applications.value = appsRes.data;

    // Local Stats Calculation
    stats.value.applied = applications.value.length;
    stats.value.shortlisted = applications.value.filter(a => a.status === 'Shortlisted').length;
    stats.value.offers = applications.value.filter(a => a.status === 'Selected').length;
    stats.value.interviews = interviewsRes.data.length;

  } catch (error) {
    console.error("Dashboard Fetch Error:", error);
  }
};

const applyForDrive = async (driveId) => {
  try {
    // ✅ FIX: Yahan bhi 'user_id' set kiya
    const studentId = localStorage.getItem('user_id');
    
    if (!studentId) {
      alert("Session expired. Please login again.");
      router.push('/login');
      return;
    }

    isApplying.value = driveId;
    
    // Post mapping to the simplified backend route
    await api.post(`/api/student/apply`, {
      student_id: studentId,
      drive_id: driveId
    });
    
    alert("Successfully applied for the placement drive!");
    await fetchDashboardData();
  } catch (error) {
    alert(error.response?.data?.message || "Eligibility check failed or already applied.");
  } finally {
    isApplying.value = null;
  }
};

onMounted(fetchDashboardData);
</script>

<style scoped>
.transition-hover {
  transition: all 0.3s ease;
}
.transition-hover:hover {
  transform: translateY(-5px);
  box-shadow: 0 .5rem 1rem rgba(0,0,0,.15)!important;
}
</style>