
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out project...'
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                echo 'Installing requirements...'

                bat '''
                    python -m venv venv
                    venv\\Scripts\\pip install -r requirements.txt
                    venv\\Scripts\\pip install pytest
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'

                bat 'venv\\Scripts\\pytest test_app.py -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Starting Flask application...'

                bat '''
                    taskkill /F /IM flask.exe 2>nul
                    set DATA_DIR=%WORKSPACE%\\data
                    set JENKINS_NODE_COOKIE=dontKillMe
                    start /B venv\\Scripts\\flask.exe --app app run --port 5001
                '''
            }
        }

        stage('Verify') {
            steps {
                echo 'Verifying application...'

                bat '''
                    curl http://localhost:5001
                    echo %BUILD_NUMBER% > version.txt
                '''

                archiveArtifacts artifacts: 'app.py,test_app.py,requirements.txt,Jenkinsfile,version.txt'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed!'
        }
    }
}
