<template>
  <div class="container py-4">
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden" style="height: 80vh;">
      <!-- Chat Header -->
      <div class="card-header bg-white py-3 border-bottom d-flex justify-content-between align-items-center">
        <div>
          <h6 class="fw-bold m-0 text-primary">Chat with Candidate</h6>
          <small class="text-muted">Application ID: #{{ route.params.appId }}</small>
        </div>
        <router-link :to="`/company/dashboard`" class="btn btn-sm btn-light border">
          <i class="bi bi-x-lg"></i>
        </router-link>
      </div>
      
      <!-- Chat Messages Area -->
      <div class="card-body overflow-auto p-4 bg-light" ref="chatBox">
        <div v-for="msg in messages" :key="msg.timestamp" 
             :class="msg.sender_id == currentUserId ? 'text-end' : 'text-start'" class="mb-3">
          <div :class="msg.sender_id == currentUserId ? 'bg-primary text-white' : 'bg-white text-dark'" 
               class="d-inline-block px-3 py-2 rounded-4 shadow-sm border" style="max-width: 75%;">
            <div class="small fw-bold mb-1" style="font-size: 0.7rem;" v-if="msg.sender_id != currentUserId">
              Candidate
            </div>
            {{ msg.message }}
            <div class="mt-1 opacity-75" style="font-size: 0.65rem;">{{ msg.timestamp }}</div>
          </div>
        </div>
        <div v-if="messages.length === 0" class="text-center py-5 text-muted">
          No messages yet. Send a greeting to start the conversation!
        </div>
      </div>

      <!-- Chat Input -->
      <div class="card-footer bg-white p-3 border-top">
        <form @submit.prevent="sendMessage" class="input-group">
          <input v-model="newMessage" type="text" class="form-control border-0 bg-light p-3 rounded-start-4" 
                 placeholder="Write a message to the student..." />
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
const currentUserId = ref(localStorage.getItem('user_id')); 

let pollInterval = null;

const scrollToBottom = async () => {
  await nextTick();
  if (chatBox.value) {
    chatBox.value.scrollTop = chatBox.value.scrollHeight;
  }
};

const fetchMessages = async (isInitial = false) => {
  try {
    const res = await api.get(`/api/company/applications/${route.params.appId}/chat`);
    if (res.data.length !== messages.value.length) {
      messages.value = res.data;
      if (isInitial) scrollToBottom();
    }
  } catch (error) {
    console.error("Chat loading error:", error);
  }
};

const sendMessage = async () => {
  if (!newMessage.value.trim()) return;
  
  const payload = {
    sender_id: currentUserId.value, // Ab exact sahi ID jayegi
    message: newMessage.value
  };

  try {
    await api.post(`/api/company/applications/${route.params.appId}/chat`, payload);
    newMessage.value = '';
    await fetchMessages();
    scrollToBottom();
  } catch (error) {
    console.error("Post error detail:", error.response?.data);
  }
};

onMounted(() => {
  // ✅ FIX: Security check - Agar ID nahi hai toh seedha login bhej do
  if (!currentUserId.value) {
    alert("Session expired or ID missing. Please login again.");
    router.push('/login');
    return;
  }

  fetchMessages(true);
  pollInterval = setInterval(() => fetchMessages(), 4000);
});

onUnmounted(() => {
  if (pollInterval) clearInterval(pollInterval);
});
</script>

<style scoped>
.rounded-start-4 { border-radius: 1rem 0 0 1rem !important; }
.rounded-end-4 { border-radius: 0 1rem 1rem 0 !important; }
.bg-light { background-color: #f8f9fa !important; }
.transition-hover:hover { transform: translateY(-2px); }
</style>