<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4">Drive Approvals</h3>
    
    <div class="card border-0 shadow-sm rounded-4 overflow-hidden">
      <div class="card-body p-0">
        <table class="table table-hover align-middle mb-0">
          <thead class="bg-light small text-uppercase">
            <tr>
              <th class="ps-4 py-3">Drive Title</th>
              <th>Company</th>
              <th class="text-end pe-4">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="isLoading">
              <td colspan="3" class="text-center py-5">Checking for new drives...</td>
            </tr>
            <tr v-else-if="drives.length === 0">
              <td colspan="3" class="text-center py-5 text-muted">No pending drives to approve.</td>
            </tr>
            <tr v-for="d in drives" :key="d.id">
              <td class="ps-4 fw-bold">{{ d.title }}</td>
              <td>{{ d.company }}</td>
              <td class="text-end pe-4">
                <button @click="handleDrive('approve', d.id)" class="btn btn-sm btn-success me-2 px-3">Approve</button>
                <button @click="handleDrive('reject', d.id)" class="btn btn-sm btn-outline-danger px-3">Reject</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api, { BASE_API_URL } from '../../api.js';

const drives = ref([]);
const isLoading = ref(false);

const fetchPendingDrives = async () => {
  isLoading.value = true;
  try {
    const res = await api.get('/api/admin/drives/pending');
    drives.value = res.data;
  } catch (err) {
    console.error(err);
  } finally {
    isLoading.value = false;
  }
};

const handleDrive = async (action, id) => {
  try {
    await api.put(`/api/admin/drives/${action}/${id}`);
    alert(`Drive ${action}d!`);
    fetchPendingDrives();
  } catch (err) {
    alert("Action failed");
  }
};

onMounted(fetchPendingDrives);
</script>