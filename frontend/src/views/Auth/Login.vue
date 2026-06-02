<template>
  <div class="container-fluid p-0 vh-100">
    <div class="row g-0 h-100">
      
      <!-- LEFT SIDEBAR (Branding Area) -->
      <div class="col-md-6 d-none d-md-flex flex-column justify-content-center align-items-center bg-primary text-white p-5">
        <div class="text-center">
          <!-- Tum chaho toh yahan image ya logo bhi laga sakte ho -->
          <h1 class="display-4 fw-bold mb-3">PPA Platform</h1>
          <p class="lead fw-light">
            Streamline your placement process. Manage drives, track applications, and crack interviews seamlessly.
          </p>
        </div>
      </div>

      <!-- RIGHT SIDE (Login Form) -->
      <div class="col-md-6 d-flex justify-content-center align-items-center bg-light">
        <div class="card border-0 shadow-sm rounded-4 p-5" style="width: 100%; max-width: 450px;">
          <div class="text-center mb-4">
            <h3 class="fw-bold text-dark">Welcome Back</h3>
            <p class="text-muted small">Login to continue </p>
          </div>

          <div v-if="errorMessage" class="alert alert-danger py-2 small text-center">
            {{ errorMessage }}
          </div>

          <form @submit.prevent="handleLogin">
            <div class="mb-3">
              <label class="form-label small fw-medium text-muted">Email Address</label>
              <input type="email" v-model="form.email" class="form-control form-control-lg bg-light" required placeholder="name@example.com" />
            </div>
            <div class="mb-4">
              <label class="form-label small fw-medium text-muted">Password</label>
              <input type="password" v-model="form.password" class="form-control form-control-lg bg-light" required placeholder="••••••••" />
            </div>
            
            <button type="submit" class="btn btn-primary btn-lg w-100 fw-bold mb-3" :disabled="isLoading">
              <span v-if="isLoading" class="spinner-border spinner-border-sm me-2"></span>
              Login
            </button>
          </form>

          <!-- REGISTER OPTION ADDED HERE -->
          <div class="text-center mt-3">
            <p class="small text-muted mb-0">
              Don't have an account? 
              <router-link to="/register" class="text-primary fw-bold text-decoration-none">
                Register here
              </router-link>
            </p>
          </div>

        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { useRouter } from 'vue-router';

const router = useRouter();
const form = ref({ email: '', password: '' });
const errorMessage = ref('');
const isLoading = ref(false);

const handleLogin = async () => {
  isLoading.value = true;
  try {
    const response = await api.post('/api/auth/login', form.value);
    
    // ✅ MAIN FIX: Role ke sath-sath User/Company ki ID aur details bhi save karo
    localStorage.setItem('user_role', response.data.role);
    localStorage.setItem('user_id', response.data.id); // Ye backend se ID aani chahiye
    localStorage.setItem('is_logged_in', 'true'); 
    
    // Optional: Agar backend email ya naam bhej raha hai toh wo bhi save kar lo
    if (response.data.email) localStorage.setItem('user_email', response.data.email);

    // Seedha redirect
    router.push(`/${response.data.role}/dashboard`);
  } catch (error) {
    errorMessage.value = "Login failed. Please check your credentials.";
    console.error("Login Error:", error);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style scoped>
/* Thodi bohot custom styling input fields ko clean dikhane ke liye */
.form-control:focus {
  border-color: #0d6efd;
  box-shadow: 0 0 0 0.25rem rgba(13, 110, 253, 0.1);
}
</style>