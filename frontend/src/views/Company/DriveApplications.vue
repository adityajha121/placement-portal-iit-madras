<template>
  <div class="container py-4">
    <h4 class="fw-bold mb-4">Applicants for Drive</h4>
    
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden">
      <table class="table table-hover align-middle mb-0">
        <thead class="bg-light small uppercase">
          <tr>
            <th class="ps-4">Student Name</th>
            <th>Branch / CGPA</th>
            <th>Status</th>
            <th class="text-end pe-4">Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="applications.length === 0">
            <td colspan="4" class="text-center text-muted py-5">No applications received yet for this drive.</td>
          </tr>
          <tr v-for="app in applications" :key="app.application_id">
            <td class="ps-4 fw-bold">{{ app.student_name }}</td>
            <td>{{ app.branch }} | {{ app.cgpa }}</td>
            <td>
              <span class="badge rounded-pill" :class="app.status === 'Shortlisted' ? 'bg-info bg-opacity-10 text-info' : (app.status === 'Applied' ? 'bg-secondary bg-opacity-10 text-secondary' : 'bg-primary bg-opacity-10 text-primary')">
                {{ app.status }}
              </span>
            </td>
            <td class="text-end pe-4">
              <!-- Actions -->
              <button v-if="app.status === 'Applied'" @click="updateStatus(app.application_id, 'Shortlisted')" class="btn btn-sm btn-success me-2 shadow-sm">
                Shortlist
              </button>
              <button v-if="app.status === 'Shortlisted'" @click="openInterviewModal(app)" class="btn btn-sm btn-primary me-2 shadow-sm">
                Interview
              </button>
              <router-link :to="`/company/chat/${app.application_id}`" class="btn btn-sm btn-dark shadow-sm">
                Chat
              </router-link>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Simple Interview Modal (Mock) -->
    <div v-if="showModal" class="modal-overlay">
      <div class="modal-content p-4 rounded-4 shadow">
        <h5 class="fw-bold">Schedule Interview for {{ selectedApp.student_name }}</h5>
        <div class="mb-3 mt-3">
          <label class="small fw-bold">Date (YYYY-MM-DD)</label>
          <input v-model="interview.date" type="date" class="form-control" />
        </div>
        <div class="mb-3">
          <label class="small fw-bold">Time (HH:MM)</label>
          <input v-model="interview.time" type="time" class="form-control" />
        </div>
        <div class="mb-4">
          <label class="small fw-bold">Meeting Link</label>
          <input v-model="interview.link" type="text" class="form-control" placeholder="Zoom/Google Meet link" />
        </div>
        <div class="d-flex gap-2">
          <button @click="scheduleInterview" class="btn btn-primary w-100 fw-bold" :disabled="isProcessing">
            <span v-if="isProcessing" class="spinner-border spinner-border-sm me-2"></span>
            Confirm
          </button>
          <button @click="closeModal" class="btn btn-light border w-100 fw-bold">Cancel</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router'; // ✅ Router added
import api, { BASE_API_URL } from '../../api.js';

const route = useRoute();
const router = useRouter(); // ✅ Router initialized
const applications = ref([]);
const showModal = ref(false);
const selectedApp = ref(null);
const isProcessing = ref(false);
const interview = ref({ date: '', time: '', link: '' });

const fetchApps = async () => {
  try {
    const res = await api.get(`/api/company/drives/${route.params.id}/applications`);
    applications.value = res.data;
  } catch (error) {
    console.error("Error fetching applications:", error);
  }
};

const updateStatus = async (id, status) => {
  try {
    await api.put(`/api/company/applications/${id}/status`, { status });
    alert("Student Shortlisted! Auto-message sent.");
    await fetchApps(); // Refresh table
  } catch (error) {
    alert("Failed to update status. Please try again.");
    console.error(error);
  }
};

const openInterviewModal = (app) => {
  selectedApp.value = app;
  showModal.value = true;
};

const closeModal = () => {
  showModal.value = false;
  // Modal band hone par form clear kar do
  interview.value = { date: '', time: '', link: '' };
};

const scheduleInterview = async () => {
  // Basic validation
  if (!interview.value.date || !interview.value.time) {
    alert("Please select both Date and Time.");
    return;
  }

  isProcessing.value = true;
  try {
    await api.post(`/api/company/applications/${selectedApp.value.application_id}/interview`, {
      interview_date: interview.value.date,
      interview_time: interview.value.time,
      meeting_link: interview.value.link
    });
    alert("Interview Scheduled Successfully!");
    closeModal();
    // Interview schedule hone ke baad status update dikhane ke liye fetchApps
    await fetchApps(); 
  } catch (error) {
    alert("Error scheduling interview. Check inputs or backend connection.");
    console.error(error);
  } finally {
    isProcessing.value = false;
  }
};

onMounted(() => {
  // ✅ FIX: Security Check
  const userId = localStorage.getItem('user_id');
  if (!userId) {
    alert("Session expired. Please login again.");
    router.push('/login');
    return;
  }

  fetchApps();
});
</script>

<style scoped>
.modal-overlay {
  position: fixed; top: 0; left: 0; width: 100%; height: 100%;
  background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center;
  z-index: 1050; /* Ensure modal stays on top */
}
.modal-content { background: white; width: 400px; }
.uppercase { text-transform: uppercase; letter-spacing: 0.5px; }
</style>