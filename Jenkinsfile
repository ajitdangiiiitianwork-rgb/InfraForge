pipeline{
  agent any

  environment{
    IMAGE_NAME = "infraforge-api"
    IMAGE_TAG = "build-${BUILD_NUMBER}"
    NET_NAME = "infraforge-net-${BUILD_NUMBER}"
    REDIS_NAME = "infraforg-redis-${BUILD_NUMBER}"
    APP_NAME = "infraforge-stage-${BUILD_NUMBER}"
  }

  stages{
    stage('1. Build Docker image'){
      steps{
        sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} ./api'
      }
    }

    stage('2. Start Ephemeral Redis'){
      steps{
        sh 'docker network create ${NET_NAME}'
        sh 'docker run -d --name ${REDIS_NAME} --network ${NET_NAME} redis:7-alpine'
      }
    }

    stage('3. Run Test Inside Built Image'){
      steps{
        sh ''' 
          docker run --rm \
          --network ${NET_NAME} \
          -e REDIS_HOST=${REDIS_NAME} \
          -e REDIS_PORT=6379 \
          ${IMAGE_NAME}:${IMAGE_TAG} \
          pytest -v
         '''
      }
    }

    stage('4. Smoke Test Live Container'){
      steps{
        sh ''' 
          docker run -d \
          --name ${APP_NAME} \
          --network ${NET_NAME} \
          -e REDIS_HOST=${REDIS_NAME} \
          -e REDIS_PORT=6379 \
          -e APP_VERSION=${IMAGE_TAG} \
          ${IMAGE_NAME}:${IMAGE_TAG}

          sleep 3

          docker run --rm \
          --network ${NET_NAME} \
          ${IMAGE_NAME}:${IMAGE_TAG} \
          python -c "import urllib.request; print(urllib.request.urlopen('http://' + '${APP_NAME}' + ':8000/health').read().decode())"
        '''
      }
    }

    stage('5. Tag Verified Release') {
      steps {
        sh 'docker tag ${IMAGE_NAME}:${IMAGE_TAG} ${IMAGE_NAME}:latest'
        echo "Verified and tagged ${IMAGE_NAME}:${IMAGE_TAG} and :latest"
      }
    }
  }

  post {
    always {
      sh 'docker rm -f ${APP_NAME} ${REDIS_NAME} 2>/dev/null || true'
      sh 'docker network rm ${NET_NAME} 2>/dev/null || true'
    }
    success {
      echo "SUCCESS: ${IMAGE_NAME}:${IMAGE_TAG} passed unit tests and live smoke test!"
    }
    failure {
      echo "FAILED: Build #${BUILD_NUMBER} failed. Temporary containers cleaned up safely."
    }
  }
}