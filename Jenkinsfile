
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out project from GitHub'
                checkout scm
            }
        }

       stage('Setup') {
    steps {
        echo 'Stopping old Flask application'

        powershell '''
            $app = Get-NetTCPConnection -LocalPort 5001 -State Listen -ErrorAction SilentlyContinue

            if ($app) {
                $app.OwningProcess | Sort-Object -Unique | ForEach-Object {
                    Stop-Process -Id $_ -Force
                }
            }
        '''

        echo 'Creating Python virtual environment'

        bat '''
            if exist venv rmdir /s /q venv

            python -m venv venv

            venv\\Scripts\\pip install -r requirements.txt
        '''
    }
}

        stage('Test') {
            steps {
                echo 'Running application tests'

                bat 'venv\\Scripts\\pytest test_app.py -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying Flask application'

                bat '''
                    set DATA_DIR=%WORKSPACE%\\data
                    set JENKINS_NODE_COOKIE=dontKillMe

                    start "FlaskApp" /B venv\\Scripts\\python.exe -m flask --app app run --host 127.0.0.1 --port 5001
                '''
            }
        }

        stage('Verify') {
            steps {
                echo 'Verifying Flask application'

                bat '''
                    ping 127.0.0.1 -n 6 > nul
                    curl --fail http://localhost:5001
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
