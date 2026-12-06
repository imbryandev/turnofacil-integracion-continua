pipeline {
    agent any
    options {
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '20'))
        skipDefaultCheckout(true)
    }
    triggers {
        // Poll SCM revisa GitHub cada dos minutos y ejecuta el job al detectar cambios.
        pollSCM('H/2 * * * *')
    }
    environment {
        COMPOSE_PROJECT_NAME = "turnofacil-ci-${BUILD_NUMBER}"
        AGENDA_PORT = '18080'
        NOTIFICATIONS_PORT = '18081'
        COMPOSE_NETWORK_NAME = "turnofacil-ci-${BUILD_NUMBER}-network"
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build') {
            steps {
                script {
                    def shortCommit = sh(script: 'git rev-parse --short=7 HEAD', returnStdout: true).trim()
                    env.GIT_COMMIT = sh(script: 'git rev-parse HEAD', returnStdout: true).trim()
                    env.IMAGE_REPOSITORY = 'turnofacil'
                    env.IMAGE_TAG = "jenkins-${env.BUILD_NUMBER}-${shortCommit}"
                }
                sh 'echo "Building $IMAGE_REPOSITORY/agenda:$IMAGE_TAG and $IMAGE_REPOSITORY/notificaciones:$IMAGE_TAG from $GIT_COMMIT"'
                sh 'docker compose build agenda notificaciones'
                sh '''docker image inspect --format '{{.RepoTags}} revision={{index .Config.Labels "org.opencontainers.image.revision"}} version={{index .Config.Labels "org.opencontainers.image.version"}}' "$IMAGE_REPOSITORY/agenda:$IMAGE_TAG" "$IMAGE_REPOSITORY/notificaciones:$IMAGE_TAG"'''
                sh 'docker compose -f compose.yaml -f compose.test.yaml build agenda-tests notificaciones-tests smoke-test'
            }
        }
        stage('Test') {
            steps {
                sh 'docker compose -f compose.yaml -f compose.test.yaml run --rm --no-deps agenda-tests'
                sh 'docker compose -f compose.yaml -f compose.test.yaml run --rm --no-deps notificaciones-tests'
                sh 'docker compose -f compose.yaml -f compose.test.yaml --profile test up --abort-on-container-exit --exit-code-from smoke-test smoke-test'
            }
        }
    }
    post {
        always {
            sh 'docker compose -f compose.yaml -f compose.test.yaml --profile test down --volumes --remove-orphans || true'
            deleteDir()
        }
    }
}
