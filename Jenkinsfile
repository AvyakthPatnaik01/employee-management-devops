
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

        stage('Deploy Application') {
            steps {
                sh '''
                    docker compose -p employee-management-devops up -d --build
                '''
                echo 'Application deployed successfully!'
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    docker compose -p employee-management-devops ps
                    curl -f http://localhost:8080/
                    curl -f http://localhost:8080/api/employees
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check Console Output.'
        }
    }
}
