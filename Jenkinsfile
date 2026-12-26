
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting code from GitHub'
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                echo 'Installing Python requirements'

                bat '''
                    python -m venv venv
                    venv\\Scripts\\python.exe -m pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests'

                bat 'venv\\Scripts\\python.exe -m pytest test_app.py -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Starting Flask application'

                bat '''
                    set DATA_DIR=%WORKSPACE%\\data
                    set JENKINS_NODE_COOKIE=dontKillMe

                    if not exist data mkdir data

                    start "FlaskApp" /B venv\\Scripts\\python.exe -m flask --app app run --host 127.0.0.1 --port 5001
                '''
            }
        }

        stage('Verify') {
            steps {
                echo 'Checking Flask application'

                bat '''
                    ping 127.0.0.1 -n 6 > nul
                    curl --fail http://localhost:5001
                    if errorlevel 1 exit /b 1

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
