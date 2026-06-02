<template>
  <div class="container py-4">
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden" style="height: 80vh;">
      <div class="card-header bg-white py-3 border-bottom d-flex justify-content-between align-items-center">
        <h6 class="fw-bold m-0 text-primary">Chat with Recruiter</h6>
        <router-link to="/student/dashboard" class="btn btn-sm btn-light border shadow-sm">
          <i class="bi bi-x-lg"></i>
        </router-link>
      </div>
      
      <div class="card-body overflow-auto p-4 bg-light" ref="chatBox">
        <div v-for="msg in messages" :key="msg.timestamp" 
             :class="msg.sender_id == userId ? 'text-end' : 'text-start'" class="mb-3">
          <div :class="msg.sender_id == userId ? 'bg-primary text-white' : 'bg-white text-dark border'" 
               class="d-inline-block px-3 py-2 rounded-4 shadow-sm" style="max-width: 70%;">
            <div class="small fw-bold mb-1" style="font-size: 0.7rem;" v-if="msg.sender_id != userId">
              Recruiter
            </div>
            {{ msg.message }}
            <div class="mt-1 opacity-75" style="font-size: 0.65rem;">{{ msg.timestamp }}</div>
          </div>
        </div>
        <div v-if="messages.length === 0" class="text-center py-5 text-muted">
          Say Hello to the recruiter!
        </div>
      </div>

      <div class="card-footer bg-white p-3 border-top">
        <form @submit.prevent="sendMessage" class="input-group">
          <input v-model="newMessage" type="text" class="form-control border-0 bg-light p-3 rounded-start-4" 
                 placeholder="Type your message..." />
          <button type="submit" class="btn btn-primary px-4 rounded-end-4" :disabled="!newMessage.trim()">
            <i class="bi bi-send-fill"></i>
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue';
import { useRoute, useRouter } from 'vue-router'; // ✅ useRouter import kiya
import api, { BASE_API_URL } from '../../api.js';

const route = useRoute();
const router = useRouter(); // ✅ Router initialize kiya
const messages = ref([]);
const newMessage = ref('');
const chatBox = ref(null);

// ✅ FIX: Fallback '|| 1' hata diya
const userId = ref(localStorage.getItem('user_id')); 
let pollInterval = null;

const scrollToBottom = async () => {
  await nextTick();
  if (chatBox.value) {
    chatBox.value.scrollTop = chatBox.value.scrollHeight;
  }
};

const fetchMessages = async (isInitial = false) => {
  try {
    const res = await api.get(`/api/student/applications/${route.params.appId}/chat`);
    if (res.data.length !== messages.value.length) {
      messages.value = res.data;
      if (isInitial) scrollToBottom();
    }
  } catch (error) {
    console.error("Fetch error:", error);
  }
};

const sendMessage = async () => {
  if (!newMessage.value.trim()) return;
  
  const payload = {
    student_user_id: userId.value, // Ab exact sahi ID jayegi
    message: newMessage.value
  };

  try {
    await api.post(`/api/student/applications/${route.params.appId}/chat`, payload);
    newMessage.value = '';
    await fetchMessages();
    scrollToBottom();
  } catch (error) {
    console.error("Chat error:", error.response?.data);
  }
};

onMounted(() => {
  // ✅ FIX: Security check - Agar ID nahi hai toh seedha login bhej do
  if (!userId.value) {
    alert("Session expired or ID missing. Please login again.");
    router.push('/login');
    return;
  }

  fetchMessages(true);
  pollInterval = setInterval(() => fetchMessages(), 4000); // Live sync every 4 sec
});

onUnmounted(() => {
  if (pollInterval) clearInterval(pollInterval);
});
</script>

<style scoped>
.rounded-start-4 { border-radius: 1rem 0 0 1rem !important; }
.rounded-end-4 { border-radius: 0 1rem 1rem 0 !important; }
.bg-light { background-color: #f8f9fa !important; }
</style>