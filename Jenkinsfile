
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

        powershell '''
            $env:DATA_DIR = "$env:WORKSPACE\\data"
            $env:JENKINS_NODE_COOKIE = "dontKillMe"

            New-Item -ItemType Directory -Force -Path $env:DATA_DIR

            $old = Get-NetTCPConnection -LocalPort 5001 -State Listen -ErrorAction SilentlyContinue

            if ($old) {
                $old.OwningProcess | Sort-Object -Unique | ForEach-Object {
                    Stop-Process -Id $_ -Force
                }
            }

            Start-Process -FilePath "$env:WORKSPACE\\venv\\Scripts\\python.exe" `
                -ArgumentList "-m flask --app app run --host 127.0.0.1 --port 5001" `
                -WorkingDirectory "$env:WORKSPACE" `
                -WindowStyle Hidden

            Write-Host "Flask application started!"
        '''
    }
}

       
stage('Verify') {
    steps {
        echo 'Checking application...'

        bat '''
            timeout /t 5 /nobreak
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
