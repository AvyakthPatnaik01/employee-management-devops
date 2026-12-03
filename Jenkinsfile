pipeline {
    agent any

    stages {
        stage('Verify Project Files') {
            steps {
                sh '''
                    test -f backend/app.py
                    test -f backend/Dockerfile
                    test -f frontend/index.html
                    test -f frontend/Dockerfile
                    test -f docker-compose.yml
                '''
                echo 'Project files verified successfully'
            }
        }

        stage('Check Docker') {
            steps {
                sh 'docker version'
            }
        }

        stage('Build Backend Image') {
            steps {
                sh 'docker build -t employee-backend:jenkins ./backend'
            }
        }

        stage('Build Frontend Image') {
            steps {
                sh 'docker build -t employee-frontend:jenkins ./frontend'
            }
        }

        stage('Validate Docker Compose') {
            steps {
                sh 'docker compose config -q'
            }
        }
    }

    post {
        success {
            echo 'Docker images built successfully!'
        }
        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
