document.addEventListener('DOMContentLoaded', () => {
    // Elementos de la UI
    const analyzeBtn = document.getElementById('analyzeBtn');
    const startDateInput = document.getElementById('startDate');
    const statusSection = document.getElementById('status');
    const statusText = document.getElementById('statusText');
    const resultsSection = document.getElementById('results');
    const summaryText = document.getElementById('summaryText');
    const analysisGraph = document.getElementById('analysisGraph');
    const graphAnalysisText = document.getElementById('graphAnalysisText');
    const audioPlayerContainer = document.getElementById('audioPlayerContainer');
    const resultsTableBody = document.querySelector('#resultsTable tbody');

    const API_BASE_URL = 'http://127.0.0.1:8000';

    analyzeBtn.addEventListener('click', async () => {
        resetUI();
        showLoading(true, 'Iniciando análisis... Este proceso puede tardar unos momentos.');

        try {
            // Construir la URL de la API con el parámetro de fecha si está presente
            const startDate = startDateInput.value;
            let apiUrl = `${API_BASE_URL}/api/analyze`;
            if (startDate) {
                apiUrl += `?start_date=${startDate}`;
            }

            showLoading(true, 'Extrayendo y analizando los datos... La IA está trabajando.');
            const response = await fetch(apiUrl);

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || `Error del servidor: ${response.status}`);
            }

            const data = await response.json();
            
            showLoading(false);
            displayResults(data);

        } catch (error) {
            showLoading(true, `Error: ${error.message}`);
            console.error('Falló el análisis:', error);
        } finally {
            analyzeBtn.disabled = false;
        }
    });

    function resetUI() {
        analyzeBtn.disabled = true;
        resultsSection.style.display = 'none';
        statusSection.style.display = 'none';
        audioPlayerContainer.innerHTML = '';
        resultsTableBody.innerHTML = '';
        summaryText.textContent = '';
        graphAnalysisText.textContent = '';
        analysisGraph.style.display = 'none';
        analysisGraph.src = '';
    }

    function showLoading(isLoading, message = '') {
        if (isLoading) {
            statusSection.style.display = 'block';
            statusText.textContent = message;
        } else {
            statusSection.style.display = 'none';
        }
    }

    function displayResults(data) {
        resultsSection.style.display = 'block';

        // Resumen de texto y análisis de la gráfica
        summaryText.textContent = data.summary || 'No se generó resumen.';
        graphAnalysisText.textContent = data.graph_analysis || 'No se generó análisis de la gráfica.';

        // Mostrar la gráfica
        if (data.graph_image_url) {
            analysisGraph.src = `${API_BASE_URL}${data.graph_image_url}`;
            analysisGraph.style.display = 'block';
        }

        // Tabla de clasificación
        if (data.classification_results && data.classification_results.length > 0) {
            data.classification_results.forEach(item => {
                const row = resultsTableBody.insertRow();
                const cell1 = row.insertCell(0);
                const cell2 = row.insertCell(1);
                cell1.textContent = item.objeto.substring(0, 150) + (item.objeto.length > 150 ? '...' : '');
                cell2.textContent = item.categoria;
            });
        }

        // Reproductor de audio con el reporte completo
        if (data.audio_file_url) {
            const audio = document.createElement('audio');
            audio.controls = true;
            audio.src = `${API_BASE_URL}${data.audio_file_url}`;
            audioPlayerContainer.appendChild(audio);
        }
    }
});