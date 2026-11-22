import hudson.plugins.git.BranchSpec
import hudson.plugins.git.GitSCM
import hudson.plugins.git.UserRemoteConfig
import hudson.triggers.SCMTrigger
import jenkins.model.Jenkins
import org.jenkinsci.plugins.workflow.cps.CpsScmFlowDefinition
import org.jenkinsci.plugins.workflow.job.WorkflowJob

def jenkins = Jenkins.get()
def jobName = 'TurnoFacil-CI'

if (jenkins.getItem(jobName) == null) {
    def repository = 'https://github.com/imbryandev/turnofacil-integracion-continua.git'
    def scm = new GitSCM(
        [new UserRemoteConfig(repository, null, null, null)],
        [new BranchSpec('*/main')],
        false,
        Collections.emptyList(),
        null,
        null,
        Collections.emptyList()
    )
    def definition = new CpsScmFlowDefinition(scm, 'Jenkinsfile')
    definition.setLightweight(true)

    def job = jenkins.createProject(WorkflowJob.class, jobName)
    job.setDescription('TurnoFácil - checkout, construcción de ambas imágenes y pruebas automáticas.')
    job.setDefinition(definition)
    job.addTrigger(new SCMTrigger('H/2 * * * *'))
    job.save()
    job.scheduleBuild2(0)
    println("TurnoFácil: job ${jobName} creado y primer build programado.")
}
