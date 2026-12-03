pipeline {
    agent any

    stages {
        stage('Verify Project Files') {
            steps {
                echo 'Checking Employee Management project files...'
                sh '''
                    test -f backend/app.py
                    test -f backend/Dockerfile
                    test -f frontend/index.html
                    test -f docker-compose.yml
                    echo "All required project files are present."
                '''
            }
        }

        stage('Check Git') {
            steps {
                sh 'git --version'
            }
        }
    }

    post {
        success {
            echo 'Employee Management CI pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Please check the build console output.'
        }
    }
}
