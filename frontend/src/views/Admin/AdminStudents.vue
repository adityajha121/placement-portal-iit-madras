<template>
  <div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h3 class="fw-bold m-0">Student Management</h3>
      <div class="w-50">
        <input type="text" v-model="searchQuery" @input="fetchStudents" class="form-control" placeholder="Search students by name..." />
      </div>
    </div>

    <div class="card border-0 shadow-sm rounded-4 overflow-hidden">
      <div class="card-body p-0">
        <table class="table table-hover align-middle mb-0">
          <thead class="bg-light small text-uppercase">
            <tr>
              <th class="ps-4 py-3">Student Name</th>
              <th>Branch</th>
              <th>Account Status</th>
              <th class="text-end pe-4">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-if="isLoading">
              <td colspan="4" class="text-center py-5">Loading students...</td>
            </tr>
            <tr v-for="s in students" :key="s.id">
              <td class="ps-4 fw-bold">{{ s.name }}</td>
              <td>{{ s.branch }}</td>
              <td>
                <span :class="s.is_active ? 'text-success' : 'text-danger'" class="small fw-bold">
                  {{ s.is_active ? '● Active' : '● Blocked' }}
                </span>
              </td>
              <td class="text-end pe-4">
                <button @click="toggleBlock(s.user_id)" :class="s.is_active ? 'btn-danger' : 'btn-success'" class="btn btn-sm px-3">
                  {{ s.is_active ? 'Block Student' : 'Unblock Student' }}
                </button>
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

const students = ref([]);
const searchQuery = ref('');
const isLoading = ref(false);

const fetchStudents = async () => {
  isLoading.value = true;
  try {
    const res = await api.get(`/api/admin/search?type=student&q=${searchQuery.value}`);
    students.value = res.data.students;
  } catch (err) {
    console.error(err);
  } finally {
    isLoading.value = false;
  }
};

const toggleBlock = async (userId) => {
  try {
    await api.put(`/api/admin/users/deactivate/${userId}`);
    fetchStudents();
  } catch (err) {
    alert("Operation failed");
  }
};

onMounted(fetchStudents);
</script>