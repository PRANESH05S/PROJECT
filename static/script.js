/* ============================================
   SMART PEST DETECTION - JAVASCRIPT
   ============================================ */

// Global state
let probabilityChart = null;

// ============================================
// UPLOAD AREA DRAG & DROP
// ============================================
function setupUploadAreas() {
    const singleUploadArea = document.getElementById('uploadArea');
    const singleFileInput = document.getElementById('singleFile');
    
    const batchUploadArea = document.getElementById('batchUploadArea');
    const batchFilesInput = document.getElementById('batchFiles');

    // Single file upload
    singleUploadArea.addEventListener('click', () => singleFileInput.click());
    singleUploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        singleUploadArea.style.borderColor = '#e74c3c';
    });
    singleUploadArea.addEventListener('dragleave', () => {
        singleUploadArea.style.borderColor = '#2ecc71';
    });
    singleUploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        singleUploadArea.style.borderColor = '#2ecc71';
        if (e.dataTransfer.files.length > 0) {
            singleFileInput.files = e.dataTransfer.files;
            handleSingleFileUpload();
        }
    });

    singleFileInput.addEventListener('change', handleSingleFileUpload);

    // Batch file upload
    batchUploadArea.addEventListener('click', () => batchFilesInput.click());
    batchUploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        batchUploadArea.style.borderColor = '#e74c3c';
    });
    batchUploadArea.addEventListener('dragleave', () => {
        batchUploadArea.style.borderColor = '#2ecc71';
    });
    batchUploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        batchUploadArea.style.borderColor = '#2ecc71';
        if (e.dataTransfer.files.length > 0) {
            batchFilesInput.files = e.dataTransfer.files;
        }
    });

    batchFilesInput.addEventListener('change', () => {
        // Just update the input, user clicks Analyze button
    });
}

// ============================================
// SINGLE FILE UPLOAD & PREDICTION
// ============================================
function handleSingleFileUpload() {
    const fileInput = document.getElementById('singleFile');
    if (fileInput.files.length === 0) return;

    const file = fileInput.files[0];
    const formData = new FormData();
    formData.append('file', file);

    showLoading(true);
    document.getElementById('singleResultContainer').style.display = 'block';
    document.getElementById('batchResultContainer').style.display = 'none';

    fetch('/predict', {
        method: 'POST',
        body: formData
    })
    .then(response => {
        if (!response.ok) throw new Error('Prediction failed');
        return response.json();
    })
    .then(data => {
        displaySinglePrediction(data);
        document.getElementById('resultsSection').style.display = 'block';
        showLoading(false);
    })
    .catch(error => {
        console.error('Error:', error);
        alert('❌ Prediction failed: ' + error.message);
        showLoading(false);
    });
}

// ============================================
// DISPLAY SINGLE PREDICTION
// ============================================
function displaySinglePrediction(data) {
    // Display image
    document.getElementById('resultImage').src = `data:image/jpeg;base64,${data.image_base64}`;

    // Display prediction details
    const pestClass = data.predicted_class;
    const confidence = (data.confidence * 100).toFixed(2);
    const affectedPercentage = data.affected_percentage.toFixed(2);
    const status = data.is_pest ? '🔴 PEST DETECTED' : '✅ HEALTHY';

    document.getElementById('predictedClass').textContent = pestClass;
    document.getElementById('predictedClass').style.color = data.is_pest ? '#e74c3c' : '#2ecc71';
    document.getElementById('confidence').textContent = `${confidence}%`;
    document.getElementById('affectedPercentage').textContent = `${affectedPercentage}%`;
    document.getElementById('status').textContent = status;
    document.getElementById('status').style.color = data.is_pest ? '#e74c3c' : '#2ecc71';

    // Display recommendations
    document.getElementById('recommendationsText').textContent = data.recommendations;

    // Create probability chart
    createProbabilityChart(data.all_probabilities);
}

// ============================================
// PROBABILITY CHART
// ============================================
function createProbabilityChart(probabilities) {
    const ctx = document.getElementById('probabilityChart');
    
    if (probabilityChart) {
        probabilityChart.destroy();
    }

    const labels = Object.keys(probabilities);
    const values = Object.values(probabilities).map(v => (v * 100).toFixed(2));
    const colors = [
        '#e74c3c',  // Red for Aphid
        '#f39c12',  // Orange for Weevil
        '#e67e22',  // Orange-red for Caterpillar
        '#2ecc71'   // Green for Healthy
    ];

    probabilityChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Probability (%)',
                data: values,
                backgroundColor: colors,
                borderColor: '#333',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        callback: function(value) {
                            return value + '%';
                        }
                    }
                }
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            }
        }
    });
}

// ============================================
// BATCH ANALYSIS
// ============================================
document.addEventListener('DOMContentLoaded', function() {
    setupUploadAreas();

    const analyzeBatchBtn = document.getElementById('analyzeBatchBtn');
    analyzeBatchBtn.addEventListener('click', handleBatchAnalysis);
});

function handleBatchAnalysis() {
    const batchFilesInput = document.getElementById('batchFiles');
    if (batchFilesInput.files.length === 0) {
        alert('⚠️ Please select images for batch analysis');
        return;
    }

    const formData = new FormData();
    for (let file of batchFilesInput.files) {
        formData.append('files', file);
    }

    showLoading(true);
    document.getElementById('batchResultContainer').style.display = 'none';
    document.getElementById('singleResultContainer').style.display = 'none';

    fetch('/batch-predict', {
        method: 'POST',
        body: formData
    })
    .then(response => {
        if (!response.ok) throw new Error('Batch prediction failed');
        return response.json();
    })
    .then(data => {
        displayBatchResults(data);
        document.getElementById('batchResultContainer').style.display = 'block';
        document.getElementById('resultsSection').style.display = 'block';
        showLoading(false);
    })
    .catch(error => {
        console.error('Error:', error);
        alert('❌ Batch analysis failed: ' + error.message);
        showLoading(false);
    });
}

// ============================================
// DISPLAY BATCH RESULTS
// ============================================
function displayBatchResults(data) {
    const analytics = data.analytics;
    const predictions = data.predictions;
    const graphs = data.graphs;

    // Update statistics
    document.getElementById('totalImages').textContent = analytics.total_images;
    document.getElementById('pestDetected').textContent = analytics.pest_detected;
    document.getElementById('healthyImages').textContent = analytics.healthy_images;
    document.getElementById('pestPercentage').textContent = 
        analytics.pest_percentage.toFixed(2) + '%';

    // Display graphs
    if (graphs.class_distribution) {
        document.getElementById('classDistGraph').src = 
            `data:image/png;base64,${graphs.class_distribution}`;
    }
    if (graphs.pest_rate) {
        document.getElementById('pestRateGraph').src = 
            `data:image/png;base64,${graphs.pest_rate}`;
    }
    if (graphs.confidence_distribution) {
        document.getElementById('confDistGraph').src = 
            `data:image/png;base64,${graphs.confidence_distribution}`;
    }

    // Populate predictions table
    const tableBody = document.getElementById('predictionsTableBody');
    tableBody.innerHTML = '';
    predictions.forEach(pred => {
        const row = document.createElement('tr');
        const statusBadge = pred.is_pest ? '🔴 PEST' : '✅ HEALTHY';
        row.innerHTML = `
            <td><strong>${pred.filename}</strong></td>
            <td>${pred.predicted_class}</td>
            <td>${(pred.confidence * 100).toFixed(2)}%</td>
            <td>${statusBadge}</td>
            <td>${pred.affected_percentage.toFixed(2)}%</td>
        `;
        tableBody.appendChild(row);
    });

    // Display average confidence per class
    const avgConfContent = document.getElementById('avgConfidenceContent');
    avgConfContent.innerHTML = '';
    Object.entries(analytics.avg_confidence_per_class).forEach(([className, avgConf]) => {
        const item = document.createElement('div');
        item.className = 'avg-confidence-item';
        item.innerHTML = `
            <div class="avg-confidence-item-class">${className}</div>
            <div class="avg-confidence-item-value">${(avgConf * 100).toFixed(2)}%</div>
        `;
        avgConfContent.appendChild(item);
    });
}

// ============================================
// LOADING SPINNER
// ============================================
function showLoading(show) {
    const spinner = document.getElementById('loadingSpinner');
    if (show) {
        spinner.style.display = 'flex';
    } else {
        spinner.style.display = 'none';
    }
}

// ============================================
// UTILITY FUNCTIONS
// ============================================
function formatDate(isoDate) {
    const date = new Date(isoDate);
    return date.toLocaleString();
}

console.log('🌾 Smart Pest Detection System - JavaScript Loaded');
