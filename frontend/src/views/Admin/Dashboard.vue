<template>
  <div>
    <h3 class="fw-bold mb-1">Admin Dashboard</h3>
    <p class="text-muted mb-4">Welcome Back, Admin! Here's what's happening today.</p>

    <!-- Top Stats Cards -->
    <div class="row mb-4">
      <div class="col-md-3">
        <div class="card border-0 shadow-sm rounded-3">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <p class="text-muted mb-1 small">Total Students</p>
              <h3 class="fw-bold mb-0">{{ stats.students }}</h3>
            </div>
            <div class="bg-primary bg-opacity-10 p-3 rounded-circle text-primary">
              <i class="bi bi-people-fill fs-4"></i>
            </div>
          </div>
        </div>
      </div>
      <div class="col-md-3">
        <div class="card border-0 shadow-sm rounded-3">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <p class="text-muted mb-1 small">Total Companies</p>
              <h3 class="fw-bold mb-0">{{ stats.companies }}</h3>
            </div>
            <div class="bg-success bg-opacity-10 p-3 rounded-circle text-success">
              <i class="bi bi-building fs-4"></i>
            </div>
          </div>
        </div>
      </div>
      <div class="col-md-3">
        <div class="card border-0 shadow-sm rounded-3">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <p class="text-muted mb-1 small">Total Drives</p>
              <h3 class="fw-bold mb-0">{{ stats.drives }}</h3>
            </div>
            <div class="bg-warning bg-opacity-10 p-3 rounded-circle text-warning">
              <i class="bi bi-briefcase-fill fs-4"></i>
            </div>
          </div>
        </div>
      </div>
      <div class="col-md-3">
        <div class="card border-0 shadow-sm rounded-3">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <p class="text-muted mb-1 small">Total Applications</p>
              <h3 class="fw-bold mb-0">{{ stats.applications }}</h3>
            </div>
            <div class="bg-info bg-opacity-10 p-3 rounded-circle text-info">
              <i class="bi bi-file-earmark-text-fill fs-4"></i>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Section -->
    <div class="row">
      <div class="col-md-8">
        <div class="card border-0 shadow-sm rounded-3 h-100">
          <div class="card-body">
            <h6 class="fw-bold mb-3">Placement Drives Overview</h6>
            <div style="height: 300px;" v-if="isDataLoaded">
              <LineChart :data="lineChartData" :options="chartOptions" />
            </div>
            <div v-else class="d-flex justify-content-center align-items-center h-100">
              <div class="spinner-border text-primary" role="status"></div>
            </div>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card border-0 shadow-sm rounded-3 h-100">
          <div class="card-body">
            <h6 class="fw-bold mb-3">Applications by Status</h6>
            <div style="height: 300px;" class="d-flex justify-content-center" v-if="isDataLoaded">
              <DoughnutChart :data="pieChartData" :options="chartOptions" />
            </div>
            <div v-else class="d-flex justify-content-center align-items-center h-100">
              <div class="spinner-border text-primary" role="status"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api, { BASE_API_URL } from '../../api.js';
import { Line as LineChart, Doughnut as DoughnutChart } from 'vue-chartjs';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
} from 'chart.js';

// Register ChartJS components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
);

// Reactive states
const stats = ref({
  students: 0,
  companies: 0,
  drives: 0,
  applications: 0
});

const isDataLoaded = ref(false);

// Chart Configuration
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'top',
    }
  }
};

// Line Chart Data (Static for now, zeros to represent empty state initially)
const lineChartData = ref({
  labels: ['May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct'],
  datasets: [
    {
      label: 'Approved',
      backgroundColor: '#198754',
      borderColor: '#198754',
      data: [0, 0, 0, 0, 0, 0],
      tension: 0.4
    },
    {
      label: 'Pending',
      backgroundColor: '#ffc107',
      borderColor: '#ffc107',
      data: [0, 0, 0, 0, 0, 0],
      tension: 0.4
    }
  ]
});

// Pie Chart Data (Reactive, connected to backend)
const pieChartData = ref({
  labels: ['Applied', 'Shortlisted', 'Selected', 'Rejected'],
  datasets: [
    {
      backgroundColor: ['#0d6efd', '#198754', '#ffc107', '#dc3545'],
      data: [0, 0, 0, 0] // Zeros initially, will be filled by API
    }
  ]
});

// Fetch Real Data from Flask API
const fetchDashboardData = async () => {
  try {
    const token = localStorage.getItem('access_token');
    
    const response = await api.get('/api/admin/dashboard', {
      headers: {
        Authorization: `Bearer ${token}`
      }
    });

    // Update Stats Cards
    stats.value = response.data.stats;

    // Update Pie Chart Data
    pieChartData.value.datasets[0].data = response.data.pie_chart_data;
    
    // Trigger re-render for charts
    isDataLoaded.value = true;

  } catch (error) {
    console.error("Error fetching dashboard data:", error);
    // If API fails (e.g., no token), show the empty charts anyway so UI doesn't look broken
    isDataLoaded.value = true; 
  }
};

onMounted(() => {
  fetchDashboardData();
});
</script>