<template>
  <div class="container py-4">
    <!-- Header with Create Button -->
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h3 class="fw-bold m-0">Manage Placement Drives</h3>
      <router-link to="/company/drives/create" class="btn btn-primary shadow-sm">
        <i class="bi bi-plus-circle me-2"></i>Create New Drive
      </router-link>
    </div>

    <!-- Drives Grid -->
    <div class="row g-4">
      <div v-if="isLoading" class="col-12 text-center py-5">
        <div class="spinner-border text-primary"></div>
      </div>

      <div v-for="drive in drives" :key="drive.id" class="col-md-6 col-lg-4">
        <div class="card border-0 shadow-sm rounded-4 h-100 transition-hover">
          <div class="card-body p-4">
            <h5 class="fw-bold text-primary mb-1">{{ drive.job_title }}</h5>
            <p class="text-muted small mb-3">Applicants: <span class="fw-bold text-dark">{{ drive.total_applicants }}</span></p>
            <div class="d-flex justify-content-between align-items-center">
              <span :class="getStatusBadgeClass(drive.status)">
                {{ drive.status }}
              </span>
              <router-link :to="`/company/drives/${drive.id}/applications`" class="btn btn-sm btn-outline-primary px-3">
                View Apps
              </router-link>
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State with Action Button -->
      <div v-if="!isLoading && drives.length === 0" class="col-12 text-center py-5">
        <div class="p-5 bg-light rounded-4 border border-dashed shadow-sm">
          <i class="bi bi-briefcase fs-1 text-muted mb-3 d-block"></i>
          <p class="text-muted">No drives found. Start by creating your first job posting!</p>
          <router-link to="/company/drives/create" class="btn btn-primary px-4 mt-2">
            Create Your First Drive
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { useRouter } from 'vue-router'; // ✅ Router import kiya

const router = useRouter(); // ✅ Router initialize kiya
const drives = ref([]);
const isLoading = ref(false);

const getStatusBadgeClass = (status) => {
  const base = 'badge px-2 py-1 ';
  if (status === 'Approved') return base + 'bg-success bg-opacity-10 text-success';
  if (status === 'Pending') return base + 'bg-warning bg-opacity-10 text-warning';
  return base + 'bg-secondary bg-opacity-10 text-secondary';
};

const fetchDrives = async () => {
  // ✅ FIX: 'company_id' ki jagah 'user_id' dhoondha aur '|| 1' fallback hata diya
  const userId = localStorage.getItem('user_id');
  
  // Security Check: Agar ID nahi hai toh seedha login par phek do
  if (!userId) {
    alert("Session expired. Please login again.");
    router.push('/login');
    return;
  }

  isLoading.value = true;
  try {
    // API call mein dynamic userId bhej di
    const res = await api.get(`/api/company/dashboard/${userId}`);
    drives.value = res.data.drives;
  } catch (error) {
    console.error("Error fetching drives:", error);
    alert("Could not load drives. Check your connection.");
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchDrives);
</script>

<style scoped>
/* Thoda sa hover effect taaki cards premium lagein */
.transition-hover {
  transition: transform 0.2s ease-in-out;
}
.transition-hover:hover {
  transform: translateY(-3px);
}
.border-dashed {
  border-style: dashed !important;
  border-width: 2px !important;
}
</style>