
pipeline {
    agent { label 'docker-linux' }

    options {
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    environment {
        COMPOSE_PROJECT_NAME = 'rag-demo'
        LLM_MODEL = 'llama3.2:1b'
        EMBED_MODEL = 'nomic-embed-text'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'docker compose build rag frontend'
            }
        }

        stage('Unit tests') {
            steps {
                sh 'docker compose run --rm --no-deps rag python -m pytest -q'
            }
        }

        stage('Prepare models') {
            steps {
                sh '''
                    docker compose up -d --wait ollama
                    docker compose exec -T ollama ollama pull "$LLM_MODEL"
                    docker compose exec -T ollama ollama pull "$EMBED_MODEL"
                '''
            }
        }

        stage('Ingest and index') {
            steps {
                sh 'docker compose run --rm rag python -m app.ingest'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker compose up -d --force-recreate rag frontend
                '''
            }
        }

        stage('Backend health check') {
            steps {
                sh '''
                    echo "Waiting for RAG backend..."

                    curl --retry 20 \
                         --retry-all-errors \
                         --retry-delay 5 \
                         --max-time 10 \
                         -fsS http://host.docker.internal:8000/health

                    echo "Backend health check passed"
                '''
            }
        }

        stage('Frontend health check') {
            steps {
                sh '''
                    echo "Waiting for Streamlit frontend..."

                    curl --retry 20 \
                         --retry-all-errors \
                         --retry-delay 5 \
                         --max-time 10 \
                         -fsS http://host.docker.internal:8502/_stcore/health

                    echo "Frontend health check passed"
                '''
            }
        }

        stage('RAG query test') {
            steps {
                sh '''
                    curl --max-time 300 \
                         -fsS \
                         -H 'Content-Type: application/json' \
                         -d '{"question":"What is Kubernetes?"}' \
                         http://host.docker.internal:8000/ask
                '''
            }
        }

    }

    post {

        failure {
            sh 'docker compose logs --tail 100 rag ollama frontend || true'
        }

        success {
            echo 'RAG application and frontend deployed successfully'
            echo 'Chat UI: http://localhost:8502'
            echo 'Backend API: http://localhost:8000/docs'
        }
    }
}
