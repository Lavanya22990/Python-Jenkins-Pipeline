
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

            New-Item -ItemType Directory -Force -Path $env:DATA_DIR

            $old = Get-NetTCPConnection -LocalPort 5001 -State Listen -ErrorAction SilentlyContinue

            if ($old) {
                $old.OwningProcess | Sort-Object -Unique | ForEach-Object {
                    Stop-Process -Id $_ -Force
                }
            }

            $python = "$env:WORKSPACE\\venv\\Scripts\\python.exe"

            $process = Start-Process -FilePath $python `
                -ArgumentList "-m flask --app app run --host 127.0.0.1 --port 5001" `
                -WorkingDirectory "$env:WORKSPACE" `
                -RedirectStandardOutput "$env:WORKSPACE\\flask.log" `
                -RedirectStandardError "$env:WORKSPACE\\flask-error.log" `
                -WindowStyle Hidden `
                -PassThru

            Write-Host "Flask started with PID: $($process.Id)"
        '''
    }
}

       

stage('Verify') {
    steps {
        echo 'Verifying Flask application...'

        powershell '''
            $success = $false

            for ($i = 1; $i -le 10; $i++) {

                try {
                    $response = Invoke-WebRequest http://localhost:5001 -UseBasicParsing

                    if ($response.StatusCode -eq 200) {
                        Write-Host "Application response:"
                        Write-Host $response.Content
                        $success = $true
                        break
                    }
                }
                catch {
                    Write-Host "Waiting for Flask..."
                }

                Start-Sleep -Seconds 2
            }

            if (-not $success) {
                Get-Content "$env:WORKSPACE\\flask-error.log" -ErrorAction SilentlyContinue
                throw "Flask application verification failed!"
            }

            Set-Content version.txt $env:BUILD_NUMBER

            Write-Host "Build version: $env:BUILD_NUMBER"
        '''

        archiveArtifacts artifacts: 'app.py,test_app.py,requirements.txt,Jenkinsfile,version.txt,flask.log'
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
