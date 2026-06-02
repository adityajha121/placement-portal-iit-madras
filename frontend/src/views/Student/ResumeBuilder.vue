<template>
  <div class="container-fluid py-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h3 class="fw-bold mb-1 text-primary">Resume Builder</h3>
        <p class="text-muted mb-0">Create an ATS-friendly resume in minutes.</p>
      </div>
      <button @click="exportToPDF" class="btn btn-success px-4 shadow-sm fw-bold">
        <i class="bi bi-file-earmark-pdf-fill me-2"></i> Export to PDF
      </button>
    </div>

    <div class="row h-100">
      <!-- LEFT SIDE: Form Inputs -->
      <div class="col-md-5 overflow-auto pe-4" style="max-height: 80vh;">
        
        <!-- Personal Details -->
        <div class="card border-0 shadow-sm rounded-4 p-4 mb-4">
          <h6 class="fw-bold text-primary mb-3">Personal Details</h6>
          <input v-model="resume.name" type="text" class="form-control mb-2" placeholder="Full Name" />
          <input v-model="resume.email" type="email" class="form-control mb-2" placeholder="Email Address" />
          <input v-model="resume.phone" type="text" class="form-control mb-2" placeholder="Phone Number" />
          <input v-model="resume.linkedin" type="text" class="form-control mb-2" placeholder="LinkedIn URL" />
          <input v-model="resume.github" type="text" class="form-control mb-2" placeholder="GitHub URL" />
        </div>

        <!-- Education -->
        <div class="card border-0 shadow-sm rounded-4 p-4 mb-4">
          <h6 class="fw-bold text-primary mb-3">Education</h6>
          <input v-model="resume.degree" type="text" class="form-control mb-2" placeholder="Degree (e.g., B.Tech Computer Science)" />
          <input v-model="resume.college" type="text" class="form-control mb-2" placeholder="College Name" />
          <div class="row">
            <div class="col-6"><input v-model="resume.cgpa" type="text" class="form-control mb-2" placeholder="CGPA" /></div>
            <div class="col-6"><input v-model="resume.gradYear" type="text" class="form-control mb-2" placeholder="Graduation Year" /></div>
          </div>
        </div>

        <!-- Skills -->
        <div class="card border-0 shadow-sm rounded-4 p-4 mb-4">
          <h6 class="fw-bold text-primary mb-3">Skills</h6>
          <textarea v-model="resume.skills" class="form-control mb-2" rows="3" placeholder="Comma separated (e.g., Python, Vue.js, SQL, Machine Learning)"></textarea>
        </div>

        <!-- Experience (NEW SECTION) -->
        <div class="card border-0 shadow-sm rounded-4 p-4 mb-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h6 class="fw-bold text-primary mb-0">Experience (Internships/Jobs)</h6>
            <button @click="addExperience" class="btn btn-sm btn-outline-primary"><i class="bi bi-plus"></i> Add</button>
          </div>
          <div v-for="(exp, index) in resume.experience" :key="'exp'+index" class="p-3 bg-light rounded-3 mb-2 border">
            <div class="d-flex justify-content-between mb-2">
              <input v-model="exp.title" type="text" class="form-control form-control-sm w-50 me-2" placeholder="Job Title (e.g., Data Analyst Intern)" />
              <button @click="removeExperience(index)" class="btn btn-sm text-danger px-2"><i class="bi bi-trash"></i></button>
            </div>
            <div class="row mb-2">
              <div class="col-6">
                <input v-model="exp.company" type="text" class="form-control form-control-sm" placeholder="Company Name" />
              </div>
              <div class="col-6">
                <input v-model="exp.duration" type="text" class="form-control form-control-sm" placeholder="Duration (e.g., Jan 2023 - Present)" />
              </div>
            </div>
            <textarea v-model="exp.description" class="form-control form-control-sm" rows="2" placeholder="Key responsibilities and achievements..."></textarea>
          </div>
        </div>

        <!-- Projects -->
        <div class="card border-0 shadow-sm rounded-4 p-4 mb-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h6 class="fw-bold text-primary mb-0">Projects</h6>
            <button @click="addProject" class="btn btn-sm btn-outline-primary"><i class="bi bi-plus"></i> Add</button>
          </div>
          <div v-for="(proj, index) in resume.projects" :key="'proj'+index" class="p-3 bg-light rounded-3 mb-2 border">
            <div class="d-flex justify-content-between">
              <input v-model="proj.title" type="text" class="form-control form-control-sm mb-2 w-75" placeholder="Project Title" />
              <button @click="removeProject(index)" class="btn btn-sm text-danger px-2"><i class="bi bi-trash"></i></button>
            </div>
            <textarea v-model="proj.description" class="form-control form-control-sm" rows="2" placeholder="Project Description..."></textarea>
          </div>
        </div>
      </div>

      <!-- RIGHT SIDE: Live A4 Preview -->
      <div class="col-md-7 bg-secondary bg-opacity-10 rounded-4 p-4 d-flex justify-content-center overflow-auto" style="max-height: 80vh;">
        <!-- A4 Page Container -->
        <div id="resume-preview" class="bg-white shadow p-5" style="width: 210mm; min-height: 297mm; font-family: 'Arial', sans-serif; color: #000;">
          
          <!-- Header -->
          <div class="text-center border-bottom border-2 border-dark pb-3 mb-3">
            <h1 class="fw-bold text-uppercase mb-1" style="font-size: 24px; letter-spacing: 1px;">{{ resume.name || 'YOUR FULL NAME' }}</h1>
            <div style="font-size: 14px;">
              {{ resume.email || 'email@example.com' }} | {{ resume.phone || '+91 9876543210' }}
              <br/>
              <span v-if="resume.linkedin">{{ resume.linkedin }}</span>
              <span v-if="resume.linkedin && resume.github"> | </span>
              <span v-if="resume.github">{{ resume.github }}</span>
            </div>
          </div>

          <!-- Education Section -->
          <div class="mb-3">
            <h5 class="fw-bold text-uppercase border-bottom border-dark pb-1 mb-2" style="font-size: 16px;">Education</h5>
            <div class="d-flex justify-content-between fw-bold">
              <span>{{ resume.college || 'University Name' }}</span>
              <span>Class of {{ resume.gradYear || '202X' }}</span>
            </div>
            <div>{{ resume.degree || 'Degree and Major' }}</div>
            <div>CGPA: {{ resume.cgpa || 'X.XX' }} / 10.0</div>
          </div>

          <!-- Skills Section -->
          <div class="mb-3">
            <h5 class="fw-bold text-uppercase border-bottom border-dark pb-1 mb-2" style="font-size: 16px;">Technical Skills</h5>
            <p style="font-size: 14px; line-height: 1.5;">
              {{ resume.skills || 'Add your skills here separated by commas.' }}
            </p>
          </div>

          <!-- Experience Section (NEW) -->
          <div class="mb-3" v-if="resume.experience.length > 0">
            <h5 class="fw-bold text-uppercase border-bottom border-dark pb-1 mb-2" style="font-size: 16px;">Experience</h5>
            <div v-for="(exp, index) in resume.experience" :key="'preview-exp'+index" class="mb-2">
              <div class="d-flex justify-content-between fw-bold" style="font-size: 15px;">
                <span>{{ exp.title || 'Job Title' }} | {{ exp.company || 'Company Name' }}</span>
                <span style="font-weight: normal; font-size: 14px;">{{ exp.duration || 'Start - End Date' }}</span>
              </div>
              <ul style="font-size: 14px; margin-bottom: 0;">
                <li>{{ exp.description || 'Description of your role and achievements.' }}</li>
              </ul>
            </div>
          </div>

          <!-- Projects Section -->
          <div class="mb-3">
            <h5 class="fw-bold text-uppercase border-bottom border-dark pb-1 mb-2" style="font-size: 16px;">Projects</h5>
            <div v-if="resume.projects.length === 0" class="text-muted" style="font-size: 14px;">No projects added yet.</div>
            
            <div v-for="(proj, index) in resume.projects" :key="'preview-proj'+index" class="mb-2">
              <div class="fw-bold" style="font-size: 15px;">{{ proj.title || 'Project Title' }}</div>
              <ul style="font-size: 14px; margin-bottom: 0;">
                <li>{{ proj.description || 'Description of what you built and technologies used.' }}</li>
              </ul>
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
import html2pdf from 'html2pdf.js';

// Reactive Resume Data State
const resume = ref({
  name: '',
  email: '',
  phone: '',
  linkedin: '',
  github: '',
  degree: '',
  college: '',
  cgpa: '',
  gradYear: '',
  skills: '',
  experience: [], // Naya field add kiya
  projects: []
});

// Experience Handlers
const addExperience = () => {
  resume.value.experience.push({ title: '', company: '', duration: '', description: '' });
};

const removeExperience = (index) => {
  resume.value.experience.splice(index, 1);
};

// Project Handlers
const addProject = () => {
  resume.value.projects.push({ title: '', description: '' });
};

const removeProject = (index) => {
  resume.value.projects.splice(index, 1);
};

// Pre-fill basic details from DB
onMounted(async () => {
  try {
    const studentId = localStorage.getItem('student_id') || 1;
    const res = await api.get(`/api/student/profile/${studentId}`);
    if (res.data) {
      resume.value.name = res.data.name;
      resume.value.degree = res.data.branch;
      resume.value.cgpa = res.data.cgpa;
      
      // Auto-add ek empty form start mein
      addExperience();
      addProject();
    }
  } catch (error) {
    console.error("Could not load profile data:", error);
    addExperience();
    addProject(); 
  }
});

// PDF Export Logic
const exportToPDF = () => {
  const element = document.getElementById('resume-preview');
  
  const opt = {
    margin:       [0.5, 0.5], 
    filename:     `${resume.value.name.replace(/\s+/g, '_')}_Resume.pdf`,
    image:        { type: 'jpeg', quality: 0.98 },
    html2canvas:  { scale: 2, useCORS: true },
    jsPDF:        { unit: 'in', format: 'a4', orientation: 'portrait' }
  };

  html2pdf().set(opt).from(element).save();
};
</script>

<style scoped>
#resume-preview {
  box-sizing: border-box;
  page-break-inside: avoid;
}
</style>