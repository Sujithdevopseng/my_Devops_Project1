pipeline {
    agent any

    stages {
        stage('Clone Code') {
            steps {
                git credentialsId: 'github-creds', url: 'https://github.com/Sujithdevopseng/my_Devops_Project1.git', branch: 'main'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t sujith-devops:latest .'
            }
        }

        stage('Docker Run') {
            steps {
                sh 'docker stop sujith-devops || true'
                sh 'docker rm sujith-devops || true'
                sh 'docker run -d --name sujith-devops -p 8000:8000 sujith-devops:latest'
            }
        }
    }
}