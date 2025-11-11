// API Base URL
const API_URL = 'http://localhost:5000/api';

let selectedFiles = [];
let allResumes = [];
let currentResults = [];

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    console.log('Page loaded, initializing...');
    setupEventListeners();
    loadResumes();
    setupDropzone();
});

// Setup Event Listeners
function setupEventListeners() {
    const fileInput = document.getElementById('fileInput');
    if (fileInput) {
        fileInput.addEventListener('change', handleFileSelect);
    }
}

// Setup Dropzone
function setupDropzone() {
    const dropzone = document.getElementById('dropzone');
    if (!dropzone) return;
    
    dropzone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropzone.classList.add('dragover');
    });
    
    dropzone.addEventListener('dragleave', () => {
        dropzone.classList.remove('dragover');
    });
    
    dropzone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropzone.classList.remove('dragover');
        const files = e.dataTransfer.files;
        handleFiles(files);
    });
}

// Handle File Select
function handleFileSelect(e) {
    const files = e.target.files;
    handleFiles(files);
}

// Handle Files
function handleFiles(files) {
    // Merge new files with existing selectedFiles and avoid duplicates by name+size
    const incoming = Array.from(files || []);
    const combined = selectedFiles.slice();

    incoming.forEach(f => {
        const exists = combined.some(c => c.name === f.name && c.size === f.size);
        if (!exists) combined.push(f);
    });

    selectedFiles = combined;

    if (selectedFiles.length > 0) {
        document.getElementById('uploadBtn').style.display = 'flex';
        renderSelectedFiles();
        showToast(`${selectedFiles.length} file(s) selected`, 'success');
    } else {
        // hide container if empty
        document.getElementById('selectedFilesContainer').style.display = 'none';
    }
}

// Render Selected Files List
function renderSelectedFiles() {
    const container = document.getElementById('selectedFilesContainer');
    const list = document.getElementById('selectedFilesList');
    const title = document.getElementById('selectedFilesTitle');

    if (!container || !list || !title) return;

    title.textContent = `Selected Files (${selectedFiles.length})`;
    list.innerHTML = '';

    selectedFiles.forEach((file, idx) => {
        const item = document.createElement('div');
        item.className = 'file-item';
        item.setAttribute('role', 'listitem');
        item.innerHTML = `
            <div class="file-left">
                <svg class="file-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg>
                <div class="file-meta">
                    <div class="file-name">${file.name}</div>
                    <div class="file-size">${formatFileSize(file.size)}</div>
                </div>
            </div>
            <button class="remove-btn" onclick="removeSelectedFile(${idx})" aria-label="Remove ${file.name}">&times;</button>
        `;

        list.appendChild(item);
    });

    container.style.display = selectedFiles.length > 0 ? 'block' : 'none';
}

// Remove selected file by index
function removeSelectedFile(index) {
    if (index < 0 || index >= selectedFiles.length) return;
    selectedFiles.splice(index, 1);
    renderSelectedFiles();
    if (selectedFiles.length === 0) {
        document.getElementById('uploadBtn').style.display = 'none';
    }
}

// Format bytes as human readable
function formatFileSize(bytes) {
    if (bytes === 0) return '0 B';
    const units = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(1024));
    return parseFloat((bytes / Math.pow(1024, i)).toFixed(1)) + ' ' + units[i];
}

// Upload Files
async function uploadFiles() {
    if (selectedFiles.length === 0) {
        showToast('Please select files first', 'warning');
        return;
    }
    
    document.getElementById('uploadProgress').style.display = 'block';
    const progressFill = document.getElementById('progressFill');
    const progressText = document.getElementById('progressText');
    
    let uploaded = 0;
    let failed = 0;
    
    for (let file of selectedFiles) {
        try {
            console.log(`Uploading file: ${file.name}`);
            const formData = new FormData();
            formData.append('file', file);
            
            const response = await fetch(`${API_URL}/upload`, {
                method: 'POST',
                body: formData
            });
            
            if (response.ok) {
                const data = await response.json();
                console.log('Upload successful:', data);
                uploaded++;
            } else {
                const error = await response.json();
                console.error(`Error uploading ${file.name}:`, error);
                failed++;
                showToast(`Error uploading ${file.name}: ${error.error}`, 'error');
            }
        } catch (error) {
            console.error(`Error uploading ${file.name}:`, error);
            failed++;
            showToast(`Error uploading ${file.name}: ${error.message}`, 'error');
        }
        
        const progress = ((uploaded + failed) / selectedFiles.length) * 100;
        progressFill.style.width = progress + '%';
        progressText.textContent = `Uploading... ${Math.round(progress)}%`;
    }
    
    setTimeout(() => {
        document.getElementById('uploadProgress').style.display = 'none';
        progressFill.style.width = '0%';
        document.getElementById('uploadBtn').style.display = 'none';
        document.getElementById('fileInput').value = '';
        selectedFiles = [];
        showToast(`${uploaded} file(s) uploaded successfully`, 'success');
        loadResumes();
    }, 500);
}

// Load All Resumes
async function loadResumes() {
    try {
        const response = await fetch(`${API_URL}/resumes`);
        const data = await response.json();
        
        if (data.success) {
            allResumes = data.resumes;
            document.getElementById('totalResumes').textContent = data.count;
            displayResumes(allResumes);
        }
    } catch (error) {
        console.error('Error loading resumes:', error);
    }
}

// Display Resumes
function displayResumes(resumes) {
    const resumesGrid = document.getElementById('resumesGrid');
    const resumesList = document.getElementById('resumesList');
    
    if (resumes.length === 0) {
        resumesList.style.display = 'none';
        return;
    }
    
    resumesList.style.display = 'block';
    resumesGrid.innerHTML = '';
    
    resumes.forEach((resume, index) => {
        const card = document.createElement('div');
        card.className = 'resume-card';
        card.innerHTML = `
            <svg class="resume-card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                <path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"></path>
                <polyline points="13 2 13 9 20 9"></polyline>
            </svg>
            <div class="resume-card-name">${resume.filename}</div>
            <div class="resume-card-actions">
                <button class="resume-card-btn view-btn" onclick="viewResume(${resume.id})">View</button>
                <button class="resume-card-btn delete-btn" onclick="deleteResume(${resume.id})">Delete</button>
            </div>
        `;
        resumesGrid.appendChild(card);
    });
}

// View Resume Details
async function viewResume(resumeId) {
    try {
        const response = await fetch(`${API_URL}/resume/${resumeId}`);
        const data = await response.json();
        
        if (data.success) {
            const resume = data.resume;
            const modal = document.getElementById('resumeModal');
            const modalBody = document.getElementById('modalBody');
            
            let skillsHtml = '';
            if (resume.skills && resume.skills.length > 0) {
                skillsHtml = `
                    <div class="modal-section">
                        <h3><svg class="modal-section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8z"></path></svg>Skills</h3>
                        <div class="skills-tags">
                            ${resume.skills.map(skill => `<span class="skill-tag">${skill}</span>`).join('')}
                        </div>
                    </div>
                `;
            }
            
            let experienceHtml = '';
            if (resume.experience && resume.experience.length > 0) {
                experienceHtml = `
                    <div class="modal-section">
                        <h3><svg class="modal-section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect><path d="M16 3v4M8 3v4"></path></svg>Experience</h3>
                        <ul class="list-items">
                            ${resume.experience.map(exp => `<li>${exp.title || 'Job Title'} ${exp.company ? '@ ' + exp.company : ''}</li>`).join('')}
                        </ul>
                    </div>
                `;
            }
            
            let educationHtml = '';
            if (resume.education && resume.education.length > 0) {
                educationHtml = `
                    <div class="modal-section">
                        <h3><svg class="modal-section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M22 10v6m0 0v6m0-6H2m0 0v6m0-6V4"></path></svg>Education</h3>
                        <ul class="list-items">
                            ${resume.education.map(edu => `<li>${edu.degree || 'Degree'}</li>`).join('')}
                        </ul>
                    </div>
                `;
            }
            
            modalBody.innerHTML = `
                <div class="modal-section">
                    <h3><svg class="modal-section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"></path></svg>Resume: ${resume.filename}</h3>
                    <div class="modal-info-group">
                        ${resume.email ? `<div class="info-item"><div class="info-label">Email</div><div class="info-value">${resume.email}</div></div>` : ''}
                        ${resume.phone ? `<div class="info-item"><div class="info-label">Phone</div><div class="info-value">${resume.phone}</div></div>` : ''}
                        ${resume.location ? `<div class="info-item"><div class="info-label">Location</div><div class="info-value">${resume.location}</div></div>` : ''}
                        <div class="info-item"><div class="info-label">Match Score</div><div class="info-value">${resume.match_score}%</div></div>
                    </div>
                </div>
                ${skillsHtml}
                ${experienceHtml}
                ${educationHtml}
            `;
            
            modal.style.display = 'flex';
        }
    } catch (error) {
        showToast('Error loading resume details', 'error');
        console.error(error);
    }
}

// Delete Resume
async function deleteResume(resumeId) {
    if (!confirm('Are you sure you want to delete this resume?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/resume/${resumeId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            showToast('Resume deleted successfully', 'success');
            loadResumes();
        } else {
            showToast('Error deleting resume', 'error');
        }
    } catch (error) {
        showToast('Error deleting resume', 'error');
        console.error(error);
    }
}

// Search Resumes
async function searchResumes() {
    const keywords = document.getElementById('searchInput').value.trim();
    
    if (!keywords) {
        showToast('Please enter keywords to search', 'warning');
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/search?keywords=${encodeURIComponent(keywords)}`);
        const data = await response.json();
        
        if (data.success) {
            currentResults = data.results;
            displayResults(currentResults);
            
            if (data.count === 0) {
                document.getElementById('noResults').style.display = 'block';
                document.getElementById('resultsContainer').style.display = 'none';
            } else {
                document.getElementById('noResults').style.display = 'none';
                document.getElementById('resultsContainer').style.display = 'block';
            }
        }
    } catch (error) {
        showToast('Error searching resumes', 'error');
        console.error(error);
    }
}

// Display Results
function displayResults(results) {
    const resultsList = document.getElementById('resultsList');
    const resultCount = document.getElementById('resultCount');
    
    resultCount.textContent = results.length;
    resultsList.innerHTML = '';
    
    results.forEach((resume, index) => {
        const skillsHtml = resume.skills && resume.skills.length > 0
            ? resume.skills.slice(0, 8).map(skill => `<span class="skill-tag">${skill}</span>`).join('')
            : '<span class="skill-tag">No skills found</span>';
        
        const item = document.createElement('div');
        item.className = 'result-item';
        item.innerHTML = `
            <div class="result-header">
                <div style="display: flex; align-items: flex-start; flex: 1;">
                    <span class="result-rank">#${index + 1}</span>
                    <div>
                        <div class="result-title">${resume.filename}</div>
                        ${resume.location ? `<div class="result-location">${resume.location}</div>` : ''}
                    </div>
                </div>
                <div class="match-badge">
                    <span>Match:</span>
                    <span class="match-percentage">${resume.match_score.toFixed(0)}%</span>
                </div>
            </div>
            
            <div class="result-meta">
                ${resume.email ? `<div class="meta-item"><strong>Email:</strong> ${resume.email}</div>` : ''}
                ${resume.phone ? `<div class="meta-item"><strong>Phone:</strong> ${resume.phone}</div>` : ''}
            </div>
            
            <div class="result-skills">
                <div class="skills-label">Skills:</div>
                <div class="skills-tags">
                    ${skillsHtml}
                </div>
            </div>
            
            <div class="result-actions">
                <button class="action-btn" onclick="viewResume(${resume.id})">View Full Details</button>
                <button class="action-btn delete-action-btn" onclick="deleteResume(${resume.id})">Delete</button>
            </div>
        `;
        
        resultsList.appendChild(item);
    });
}

// Switch Tabs
function switchTab(tabName) {
    // Hide all tabs
    const tabs = document.querySelectorAll('.tab-content');
    tabs.forEach(tab => tab.classList.remove('active'));
    
    // Deactivate all buttons
    const buttons = document.querySelectorAll('.tab-button');
    buttons.forEach(btn => btn.classList.remove('active'));
    
    // Show selected tab
    document.getElementById(tabName + 'Tab').classList.add('active');
    
    // Activate selected button
    event.target.classList.add('active');
    
    if (tabName === 'filter') {
        document.getElementById('emptyState').style.display = allResumes.length === 0 ? 'block' : 'none';
    }
}

// Download Results
async function downloadResults(format) {
    try {
        const response = await fetch(`${API_URL}/download/${format}`);
        
        if (!response.ok) {
            showToast('Error downloading file', 'error');
            return;
        }
        
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `resumes.${format}`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        
        showToast(`Downloaded as ${format.toUpperCase()}`, 'success');
    } catch (error) {
        showToast('Error downloading file', 'error');
        console.error(error);
    }
}

// Sort Results
function sortResults(e) {
    e.preventDefault();
    currentResults.sort((a, b) => b.match_score - a.match_score);
    displayResults(currentResults);
    showToast('Results sorted by match score', 'success');
}

// Clear All
async function clearAll(e) {
    e.preventDefault();
    
    if (!confirm('Are you sure you want to delete all resumes? This cannot be undone.')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/clear-all`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            showToast('All resumes cleared', 'success');
            loadResumes();
            document.getElementById('totalResumes').textContent = '0';
        } else {
            showToast('Error clearing resumes', 'error');
        }
    } catch (error) {
        showToast('Error clearing resumes', 'error');
        console.error(error);
    }
}

// Close Modal
function closeModal() {
    document.getElementById('resumeModal').style.display = 'none';
}

// Close modal when clicking outside
document.addEventListener('click', function(event) {
    const modal = document.getElementById('resumeModal');
    if (event.target === modal) {
        closeModal();
    }
});

// Show Toast Notification
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast show ${type}`;
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Keyboard shortcut for search
document.addEventListener('keydown', function(e) {
    if (e.ctrlKey && e.key === 'f') {
        e.preventDefault();
        document.querySelector('.tab-button:nth-child(2)').click();
        document.getElementById('searchInput').focus();
    }
});
