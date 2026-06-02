<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4">My Interviews</h3>
    
    <div class="row g-4">
      <div v-for="interview in interviews" :key="interview.id" class="col-md-6">
        <div class="card border-0 shadow-sm rounded-4 h-100 transition-hover">
          <div class="card-body p-4">
            <div class="d-flex justify-content-between mb-3">
              <span class="badge bg-primary bg-opacity-10 text-primary">{{ interview.round_name }}</span>
              <span class="text-muted small fw-bold">{{ interview.date }} | {{ interview.time }}</span>
            </div>
            <h5 class="fw-bold">{{ interview.job_title }}</h5>
            <p class="text-muted small mb-3"><i class="bi bi-building"></i> {{ interview.company }}</p>
            
            <a v-if="interview.meeting_link" :href="interview.meeting_link" target="_blank" class="btn btn-sm btn-success w-100 fw-bold shadow-sm">
              Join Interview <i class="bi bi-camera-video ms-1"></i>
            </a>
            <span v-else class="text-muted small fst-italic">Link will be shared soon.</span>
          </div>
        </div>
      </div>
      
      <!-- Styled Empty State -->
      <div v-if="interviews.length === 0" class="col-12 text-center py-5">
        <div class="p-5 bg-light rounded-4 border border-dashed shadow-sm">
          <i class="bi bi-calendar2-x fs-1 text-muted mb-3 d-block"></i>
          <p class="text-muted mb-0">No interviews scheduled yet. Keep applying!</p>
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
const interviews = ref([]);

onMounted(async () => {
  // ✅ FIX: 'student_id' ki jagah 'user_id' liya aur '|| 1' hata diya
  const userId = localStorage.getItem('user_id');
  
  // Security Check: ID nahi mili toh redirect
  if (!userId) {
    alert("Session expired. Please login again.");
    router.push('/login');
    return;
  }

  try {
    // Exact correct ID backend ko jayegi
    const res = await api.get(`/api/student/interviews/${userId}`);
    interviews.value = res.data;
  } catch (err) {
    console.error("Error fetching interviews:", err);
  }
});
</script>

<style scoped>
/* Hover effect taaki card clicky lage */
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