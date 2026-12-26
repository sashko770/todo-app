pipeline {
    agent any

    stages {
        stage('Clone Repository') {
            steps {
                git branch: 'main', url: 'https://github.com/sashko770/todo-app.git'
            }
        }
        stage('Build & Deploy with Docker') {
            steps {
                sh 'docker compose up -d --build'
            }
        }
        stage('Verify Running Containers') {
            steps {
                sh 'docker ps'
            }
        }
    }
}
