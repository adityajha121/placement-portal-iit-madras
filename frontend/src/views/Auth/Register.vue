<template>
  <div class="container-fluid bg-light d-flex justify-content-center align-items-center min-vh-100 py-5">
    <div class="card border-0 shadow-sm rounded-4 p-4" style="width: 100%; max-width: 500px;">
      <div class="text-center mb-4">
        <h3 class="fw-bold text-primary">Create an Account</h3>
        <p class="text-muted">Join the Placement Portal</p>
      </div>

      <!-- Role Selection Tabs -->
      <ul class="nav nav-pills nav-fill mb-4 p-1 bg-light rounded-3 border">
        <li class="nav-item">
          <button class="nav-link" :class="{ active: role === 'student' }" @click="role = 'student'">Student</button>
        </li>
        <li class="nav-item">
          <button class="nav-link" :class="{ active: role === 'company' }" @click="role = 'company'">Company</button>
        </li>
      </ul>

      <div v-if="message" :class="`alert alert-${msgType} py-2 small text-center`">
        {{ message }}
      </div>

      <!-- Registration Form -->
      <form @submit.prevent="handleRegister">
        
        <!-- Common Fields -->
        <div class="mb-3">
          <label class="form-label small fw-medium">Email Address</label>
          <input type="email" v-model="form.email" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label small fw-medium">Password</label>
          <input type="password" v-model="form.password" class="form-control" required />
        </div>

        <!-- Student Specific Fields -->
        <div v-if="role === 'student'">
          <div class="mb-3">
            <label class="form-label small fw-medium">Full Name</label>
            <input type="text" v-model="form.name" class="form-control" required />
          </div>
          <div class="row">
            <div class="col-md-4 mb-3">
              <label class="form-label small fw-medium">Branch</label>
              <input type="text" v-model="form.branch" class="form-control" required placeholder="e.g. CSE" />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label small fw-medium">CGPA</label>
              <input type="number" step="0.01" v-model="form.cgpa" class="form-control" required />
            </div>
            <div class="col-md-4 mb-3">
              <label class="form-label small fw-medium">Grad Year</label>
              <input type="number" v-model="form.grad_year" class="form-control" required />
            </div>
          </div>
        </div>

        <!-- Company Specific Fields -->
        <div v-if="role === 'company'">
          <div class="mb-3">
            <label class="form-label small fw-medium">Company Name</label>
            <input type="text" v-model="form.company_name" class="form-control" required />
          </div>
          <div class="mb-3">
            <label class="form-label small fw-medium">HR Contact Name</label>
            <input type="text" v-model="form.hr_contact" class="form-control" required />
          </div>
          <div class="mb-3">
            <label class="form-label small fw-medium">Website (Optional)</label>
            <input type="url" v-model="form.website" class="form-control" placeholder="https://" />
          </div>
        </div>
        
        <button type="submit" class="btn btn-primary w-100 fw-bold mt-2 mb-3" :disabled="isLoading">
          <span v-if="isLoading" class="spinner-border spinner-border-sm me-2"></span>
          Register as {{ role === 'student' ? 'Student' : 'Company' }}
        </button>
      </form>

      <div class="text-center mt-2 small">
        Already have an account? <router-link to="/login" class="text-decoration-none">Login here</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { useRouter } from 'vue-router';

const router = useRouter();
const role = ref('student'); // default tab
const isLoading = ref(false);
const message = ref('');
const msgType = ref('danger'); // 'danger' for error, 'success' for success

const form = ref({
  email: '', password: '', 
  name: '', branch: '', cgpa: '', grad_year: '', // student fields
  company_name: '', hr_contact: '', website: ''  // company fields
});

const handleRegister = async () => {
  isLoading.value = true;
  message.value = '';

  const endpoint = role.value === 'student'
    ? `${BASE_API_URL}/api/auth/register/student`
    : `${BASE_API_URL}/api/auth/register/company`;

  try {
    const response = await api.post(endpoint, form.value);
    msgType.value = 'success';
    message.value = response.data.message;
    
    // Auto redirect to login after 2 seconds
    setTimeout(() => {
      router.push('/login');
    }, 2000);

  } catch (error) {
    msgType.value = 'danger';
    message.value = error.response?.data?.message || 'Registration failed. Please check your details.';
  } finally {
    isLoading.value = false;
  }
};
</script>