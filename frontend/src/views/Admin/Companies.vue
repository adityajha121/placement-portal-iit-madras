<template>
  <div class="container-fluid py-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h3 class="fw-bold m-0">Company Directory</h3>
        <p class="text-muted small">Manage all registered companies and their access.</p>
      </div>
      <div class="d-flex gap-2 w-50">
        <input type="text" v-model="searchQuery" @input="fetchCompanies" class="form-control" placeholder="Search company name..." />
        <button @click="fetchCompanies" class="btn btn-primary">
          <i class="bi bi-search"></i>
        </button>
      </div>
    </div>

    <div class="card border-0 shadow-sm rounded-4 overflow-hidden">
      <div class="card-body p-0">
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="bg-light text-muted small text-uppercase">
              <tr>
                <th class="ps-4 py-3">Company Details</th>
                <th>Approval Status</th>
                <th>Account Access</th>
                <th class="text-end pe-4">Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="isLoading">
                <td colspan="4" class="text-center py-5">Loading directory...</td>
              </tr>
              <tr v-else-if="companies.length === 0">
                <td colspan="4" class="text-center py-5 text-muted">No companies found.</td>
              </tr>
              
              <tr v-for="c in companies" :key="c.id">
                <td class="ps-4">
                  <div class="fw-bold text-dark">{{ c.company_name }}</div>
                  <div class="small text-muted">{{ c.hr_contact }} | <a :href="c.website" target="_blank" class="text-decoration-none">Website</a></div>
                </td>
                <td>
                  <span :class="getStatusBadge(c.status)">{{ c.status }}</span>
                </td>
                <td>
                  <span :class="c.is_active ? 'text-success' : 'text-danger'" class="fw-bold small">
                    {{ c.is_active ? '● Active' : '● Blocked' }}
                  </span>
                </td>
                <td class="text-end pe-4">
                  <!-- Approve/Reject buttons only for Pending -->
                  <div v-if="c.status === 'Pending'" class="btn-group me-2">
                    <button @click="handleApproval('approve', c.id)" class="btn btn-sm btn-success">Approve</button>
                    <button @click="handleApproval('reject', c.id)" class="btn btn-sm btn-outline-danger">Reject</button>
                  </div>
                  
                  <!-- Toggle Block/Unblock -->
                  <button @click="toggleBlock(c.user_id)" :class="c.is_active ? 'btn-danger' : 'btn-success'" class="btn btn-sm px-3 shadow-sm">
                    {{ c.is_active ? 'Block' : 'Unblock' }}
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api, { BASE_API_URL } from '../../api.js';

const companies = ref([]);
const searchQuery = ref('');
const isLoading = ref(false);

const fetchCompanies = async () => {
  isLoading.value = true;
  try {
    // API fetches all companies if searchQuery is empty
    const response = await api.get(`/api/admin/search?type=company&q=${searchQuery.value}`);
    companies.value = response.data.companies;
  } catch (error) {
    console.error("Error fetching companies:", error);
  } finally {
    isLoading.value = false;
  }
};

const handleApproval = async (action, id) => {
  try {
    await api.put(`/api/admin/companies/${action}/${id}`);
    fetchCompanies(); // Refresh list
  } catch (error) {
    alert("Action failed.");
  }
};

const toggleBlock = async (userId) => {
  try {
    await api.put(`/api/admin/users/deactivate/${userId}`);
    fetchCompanies(); // Refresh list
  } catch (error) {
    alert("Block toggle failed.");
  }
};

const getStatusBadge = (status) => {
  const base = "badge rounded-pill px-3 py-2 ";
  if (status === 'Approved') return base + "bg-success bg-opacity-10 text-success";
  if (status === 'Pending') return base + "bg-warning bg-opacity-10 text-warning";
  return base + "bg-danger bg-opacity-10 text-danger";
};

onMounted(fetchCompanies);
</script>