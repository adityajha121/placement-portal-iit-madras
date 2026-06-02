<template>
  <div class="container py-4">
    <div class="card border-0 shadow-sm rounded-4 p-4">
      <h4 class="fw-bold mb-4">Edit My Profile</h4>
      
      <form @submit.prevent="updateProfile">
        <div class="row g-3">
          <div class="col-md-6">
            <label class="form-label small fw-bold">Full Name</label>
            <input type="text" v-model="profile.name" class="form-control" required />
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold">Branch</label>
            <input type="text" v-model="profile.branch" class="form-control" required />
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold">Current CGPA</label>
            <input type="number" step="0.01" v-model="profile.cgpa" class="form-control" required />
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold">Graduation Year</label>
            <input type="number" v-model="profile.grad_year" class="form-control" required />
          </div>
          <div class="col-12">
            <label class="form-label small fw-bold">Upload Resume (PDF)</label>
            <input type="file" @change="handleFileUpload" class="form-control" accept=".pdf,.doc,.docx" />
            <div v-if="profile.resume_url" class="mt-2 small">
              <a :href="BASE_API_URL + '/' + profile.resume_url" target="_blank" class="text-primary fw-bold text-decoration-none">
                <i class="bi bi-file-earmark-pdf"></i> View Current Resume
              </a>
            </div>
          </div>
        </div>
        
        <div class="mt-4">
          <button type="submit" class="btn btn-primary px-4 shadow-sm fw-bold" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            {{ loading ? 'Updating...' : 'Save Profile' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router'; // ✅ Router import kiya
import api, { BASE_API_URL } from '../../api.js';

const router = useRouter(); // ✅ Router initialize kiya
const profile = ref({ name: '', branch: '', cgpa: '', grad_year: '', resume_url: '' });
const resumeFile = ref(null);
const loading = ref(false);

const fetchProfile = async () => {
  // ✅ FIX: 'student_id' ki jagah 'user_id' aur fallback remove kiya
  const userId = localStorage.getItem('user_id');
  
  if (!userId) {
    alert("Session expired. Please login again.");
    router.push('/login');
    return;
  }

  try {
    // ✅ FIX: Backend update ke hisaab se route /profile/manage/ kar diya
    const res = await api.get(`/api/student/profile/manage/${userId}`);
    // Purana data retain karte hue naya data merge kar diya
    profile.value = { ...profile.value, ...res.data };
  } catch (err) {
    console.error("Fetch profile error:", err);
  }
};

const handleFileUpload = (event) => {
  resumeFile.value = event.target.files[0];
};

const updateProfile = async () => {
  const userId = localStorage.getItem('user_id');
  
  if (!userId) {
    router.push('/login');
    return;
  }

  loading.value = true;
  
  // File upload ke liye FormData zaroori hai
  const formData = new FormData();
  if (profile.value.name) formData.append('name', profile.value.name);
  if (profile.value.branch) formData.append('branch', profile.value.branch);
  if (profile.value.cgpa) formData.append('cgpa', profile.value.cgpa);
  if (profile.value.grad_year) formData.append('grad_year', profile.value.grad_year);
  
  if (resumeFile.value) {
    formData.append('resume', resumeFile.value);
  }

  try {
    // PUT request ke liye wahi purana route chalega
    const res = await api.put(`/api/student/profile/${userId}`, formData);
    alert("Profile Updated Successfully!");
    
    // Agar backend resume_url bhej raha hai toh usko update kar do
    if (res.data.resume_url) {
      profile.value.resume_url = res.data.resume_url;
    }
    
    await fetchProfile();
  } catch (err) {
    console.error(err);
    alert("Failed to update profile. Check backend connection.");
  } finally {
    loading.value = false;
  }
};

onMounted(fetchProfile);
</script>

<style scoped>
.form-control:focus {
  border-color: #0d6efd;
  box-shadow: 0 0 0 0.25rem rgba(13, 110, 253, 0.1);
}
</style>