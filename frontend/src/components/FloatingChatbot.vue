<template>
  <div>
    <!-- Floating Button -->
    <button v-if="!isOpen" @click="isOpen = true" class="btn btn-primary rounded-circle shadow-lg chatbot-btn d-flex align-items-center justify-content-center">
      <i class="bi bi-robot fs-3"></i>
    </button>

    <!-- Chat Window -->
    <div v-else class="card shadow-lg chatbot-window border-0 d-flex flex-column">
      <div class="card-header bg-primary text-white d-flex justify-content-between align-items-center py-3 border-0">
        <span class="fw-bold"><i class="bi bi-stars me-2 text-warning"></i> Placement AI Guide</span>
        <button @click="isOpen = false" class="btn btn-sm btn-primary border-0 px-2 py-0 fs-5"><i class="bi bi-x-lg"></i></button>
      </div>
      
      <div class="card-body overflow-auto p-3 bg-light flex-grow-1" ref="chatBody">
        <div v-for="(msg, index) in messages" :key="index" :class="msg.role === 'user' ? 'text-end' : 'text-start'" class="mb-3">
          <div :class="msg.role === 'user' ? 'bg-primary text-white' : 'bg-white text-dark border'" 
               class="d-inline-block px-3 py-2 rounded-4 shadow-sm text-start" style="max-width: 85%; font-size: 0.9rem;">
            <span v-if="msg.role === 'model'" class="fw-bold d-block mb-1 text-primary" style="font-size: 0.75rem;">AI Guide</span>
            <div v-html="formatText(msg.text)"></div>
          </div>
        </div>

        <div v-if="isLoading" class="text-start mb-2">
          <div class="d-inline-block px-3 py-2 rounded-4 shadow-sm bg-white border text-muted" style="font-size: 0.85rem;">
            <span class="spinner-grow spinner-grow-sm text-primary me-1" role="status"></span> Thinking...
          </div>
        </div>
      </div>

      <div class="card-footer bg-white p-2 border-top">
        <form @submit.prevent="sendMessage" class="input-group">
          <input v-model="userInput" type="text" class="form-control border-0 bg-light rounded-start-4 ps-3" 
                 placeholder="Ask about interviews..." :disabled="isLoading" />
          <button type="submit" class="btn btn-primary rounded-end-4 px-3" :disabled="!userInput.trim() || isLoading">
            <i class="bi bi-send-fill"></i>
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue';
import api, { BASE_API_URL } from '../api.js';

const isOpen = ref(false);
const userInput = ref('');
const isLoading = ref(false);
const chatBody = ref(null);

const messages = ref([
  { role: 'model', text: 'Hi! I am your AI Placement Guide. How can I help you today?' }
]);

const scrollToBottom = async () => {
  await nextTick();
  if (chatBody.value) chatBody.value.scrollTop = chatBody.value.scrollHeight;
};

const formatText = (text) => {
  return text.replace(/\*\*(.*?)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>');
};

const sendMessage = async () => {
  if (!userInput.value.trim()) return;
  
  const userText = userInput.value;
  messages.value.push({ role: 'user', text: userText });
  userInput.value = '';
  isLoading.value = true;
  scrollToBottom();

  try {
    // Calling your Flask Backend instead of Google Direct
    const response = await api.post('/api/chatbot', {
      message: userText
    });

    messages.value.push({ role: 'model', text: response.data.reply });
  } catch (error) {
    console.error("Chatbot Error:", error);
    messages.value.push({ role: 'model', text: "🚨 Backend unreachable. Make sure Flask is running!" });
  } finally {
    isLoading.value = false;
    scrollToBottom();
  }
};
</script>

<style scoped>
.chatbot-btn { position: fixed; bottom: 30px; right: 30px; width: 65px; height: 65px; z-index: 1050; transition: transform 0.3s ease; }
.chatbot-btn:hover { transform: scale(1.1); }
.chatbot-window { position: fixed; bottom: 30px; right: 30px; width: 380px; height: 550px; z-index: 1050; border-radius: 1rem; overflow: hidden; animation: slideUp 0.3s ease-out; box-shadow: 0 10px 30px rgba(0,0,0,0.2) !important; }
@keyframes slideUp { from { opacity: 0; transform: translateY(20px) scale(0.95); } to { opacity: 1; transform: translateY(0) scale(1); } }
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-thumb { background: #ccc; border-radius: 4px; }
</style>