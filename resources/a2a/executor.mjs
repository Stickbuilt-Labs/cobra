// Offline, single-writer fixture. One approved assignment per temporary directory.
import assert from 'node:assert/strict'
import { createHash, randomUUID } from 'node:crypto'
import { existsSync, readFileSync, renameSync, writeFileSync } from 'node:fs'

const read = path => JSON.parse(readFileSync(path, 'utf8'))
const assignment = {
  mapping: 'cobra-a2a/1', assignmentId: 'a-7', taskId: 't-4', goalId: 'g-2',
  dialogueId: 'd-3', domainId: 'inventory', coordinator: 'secondary',
  worker: 'counter', governance: 'policy@4', approvalRef: 'ok-1',
  action: 'sum', source: 'counts@2', output: 'total@1'
}
const { assignmentId, output } = assignment
const isId = value => typeof value === 'string' && value.trim().length > 0

function handle(operation, request) {
  // The test harness supplies the peer identity and controls outside the message.
  const { peer, local, shared, revision, grant, approval, now } = read('worker.json')
  assert.equal(peer, assignment.coordinator)
  assert.equal(revision, assignment.governance)
  assert(local === true && shared === true && grant === true)
  const fresh = !existsSync('remote.json')
  const task = fresh ? { id: randomUUID(), contextId: randomUUID() } : read('remote.json')
  const { id, contextId } = task
  assert(isId(id) && isId(contextId))
  if (!fresh) assert.equal(task.metadata.assignmentId, assignmentId)
  if (operation === 'GetTask') {
    assert(!fresh)
    assert.deepEqual(request, { id, historyLength: 0 })
    return task
  }

  assert.equal(operation, 'SendMessage')
  assert(!existsSync('remote.tmp'))
  assert.equal(approval.id, assignment.approvalRef)
  assert(approval.active === true && Number.isSafeInteger(now) &&
    Number.isSafeInteger(approval.expires) && now < approval.expires)
  assert.deepEqual(approval.assignment, assignment)
  assert.deepEqual(approval.input, [12, 18, 20])
  const { messageId } = request.message
  assert(isId(messageId))
  if (!fresh) {
    assert.equal(task.status.state, 'TASK_STATE_INPUT_REQUIRED')
    assert.notEqual(messageId, task.metadata.messageId)
    assert.notEqual(messageId, task.status.message.messageId)
  }

  const data = fresh ? assignment : { assignmentId, counts: approval.input }
  const message = { role: 'ROLE_USER', messageId, parts: [{ mediaType: 'application/json', data }] }
  if (!fresh) Object.assign(message, { taskId: id, contextId })
  assert.deepEqual(request, { message, configuration: { historyLength: 0 } })

  task.metadata = { assignmentId, messageId }
  if (fresh) {
    task.status = {
      state: 'TASK_STATE_INPUT_REQUIRED',
      message: {
        role: 'ROLE_AGENT', messageId: randomUUID(), taskId: id, contextId,
        parts: [{ text: 'Provide counts@2' }]
      }
    }
  } else {
    const total = request.message.parts[0].data.counts.reduce((a, b) => a + b, 0)
    // An interrupted publication requires reconciliation. Never replace the output.
    writeFileSync('total.txt', String(total) + '\n', { flag: 'wx' })
    const sha256 = createHash('sha256').update(readFileSync('total.txt')).digest('hex')
    const receipt = { assignmentId, runId: randomUUID(), output, sha256 }
    task.status = { state: 'TASK_STATE_COMPLETED' }
    task.artifacts = [{
      artifactId: 'summary', parts: [{ mediaType: 'application/json', data: receipt }]
    }]
  }
  writeFileSync('remote.tmp', JSON.stringify(task), { flag: 'wx' })
  renameSync('remote.tmp', 'remote.json')
  return { task }
}

try {
  console.log(JSON.stringify(handle(process.argv[2], read(0))))
} catch {
  // A failed operation has no trusted result. Keep request data out of diagnostics.
  process.exitCode = 1
}
