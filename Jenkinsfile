pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t mon-pipeline:latest .'
            }
        }

        stage('Run Bronze') {
            steps {
                sh 'docker run -v $PWD:/app mon-pipeline python bronze_ingest.py'
            }
        }

        stage('Run Silver') {
            steps {
                sh 'docker run -v $PWD:/app mon-pipeline python silver_clean.py'
            }
        }

        stage('Run Gold') {
            steps {
                sh 'docker run -v $PWD:/app mon-pipeline python gold_agg.py'
            }
        }
    }
}
