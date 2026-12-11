
pipeline {
    agent { label 'docker-linux' }

    options {
        disableConcurrentBuilds()
    }

    environment {
        COMPOSE_PROJECT_NAME = 'rag-demo'
		LLM_MODEL = 'llama3.2:1b'

    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'docker compose build rag'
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
                    docker compose exec -T ollama ollama pull llama3.2:1b
                    docker compose exec -T ollama ollama pull nomic-embed-text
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
				sh 'docker compose up -d --force-recreate rag'
			}
		}

        stage('Health check') {
            steps {
                sh '''
                    curl --retry 15 \
                         --retry-connrefused \
                         --retry-delay 2 \
                         --max-time 10 \
                         -fsS http://host.docker.internal:8000/health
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
            sh 'docker compose logs --tail 100 rag ollama || true'
        }

        success {
            echo 'RAG application deployed successfully'
        }
    }
}
