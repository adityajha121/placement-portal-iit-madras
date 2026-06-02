<template>
  <div class="container py-4">
    <div class="card border-0 shadow-sm rounded-4 p-4">
      <h4 class="fw-bold mb-4">Create New Placement Drive</h4>
      <form @submit.prevent="submitDrive">
        <div class="row g-3">
          <div class="col-md-6">
            <label class="form-label small fw-bold">Job Title</label>
            <input type="text" v-model="form.job_title" class="form-control" placeholder="e.g. Software Engineer" required />
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-bold">Eligibility Branch</label>
            <input type="text" v-model="form.eligibility_branch" class="form-control" placeholder="e.g. CS, IT, EXTC" required />
          </div>
          <div class="col-md-4">
            <label class="form-label small fw-bold">Min CGPA</label>
            <input type="number" step="0.1" v-model="form.eligibility_cgpa" class="form-control" required />
          </div>
          <div class="col-md-4">
            <label class="form-label small fw-bold">Passing Year</label>
            <input type="number" v-model="form.eligibility_year" class="form-control" required />
          </div>
          <div class="col-md-4">
            <label class="form-label small fw-bold">Application Deadline</label>
            <input type="date" v-model="form.application_deadline" class="form-control" required />
          </div>
          <div class="col-12">
            <label class="form-label small fw-bold">Job Description</label>
            <textarea v-model="form.job_description" class="form-control" rows="4" placeholder="Mention roles, responsibilities, and skills..." required></textarea>
          </div>
        </div>
        <div class="mt-4">
          <button type="submit" class="btn btn-primary px-4 fw-bold" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            {{ loading ? 'Posting...' : 'Post Drive' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { useRouter } from 'vue-router';

const router = useRouter();
const loading = ref(false);
const form = ref({
  job_title: '',
  job_description: '',
  eligibility_branch: '',
  eligibility_cgpa: '',
  eligibility_year: '',
  application_deadline: ''
});

const submitDrive = async () => {
  loading.value = true;
  
  // ✅ FIX: 'company_id' ki jagah 'user_id' use kiya aur default 1 hata diya
  const userId = localStorage.getItem('user_id'); 
  
  // Agar ID nahi mili toh error dekar login par bhej do
  if (!userId) {
    alert("Session expired or missing ID. Please login again.");
    router.push('/login');
    loading.value = false;
    return;
  }

  try {
    await api.post('/api/company/drives', {
      ...form.value,
      // Backend api mein humne 'company_id' key bhejne ka logic rakha tha jo asal mein user_id pakadta hai
      company_id: userId 
    });
    
    alert("Drive created! Waiting for Admin approval.");
    router.push('/company/dashboard');
  } catch (error) {
    alert("Error: " + (error.response?.data?.message || "Failed to create drive"));
  } finally {
    loading.value = false;
  }
};
</script>