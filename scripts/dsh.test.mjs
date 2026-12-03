import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { test } from 'node:test'
import { apply, inject, name } from '../index.js'

const manifest = JSON.parse(await readFile(new URL('../package.json', import.meta.url), 'utf8'))

test('bundle metadata and local-only provider', async () => {
  assert.deepEqual(inject, ['skills'])
  assert.equal(manifest.dsh.bundle.patch, './cordis.patch.yml')
  assert.equal(manifest.name, 'dsh-plugin-paper-reading')
  assert.equal(manifest.exports['.'], './index.js')
  assert.equal(manifest.scripts, undefined)
  assert.equal(manifest.dependencies, undefined)
  const patch = await readFile(new URL('../cordis.patch.yml', import.meta.url), 'utf8')
  assert.ok(patch.includes(manifest.name))
  assert.ok(patch.includes(name))
  let provider
  apply({ skills: { registerProvider(factory) { provider = factory() } } })
  assert.equal(provider.name, name)
  const rows = await provider.list()
  assert.equal(rows.length, 1)
  assert.equal(rows[0].name, 'paper-reading')
  assert.deepEqual(rows[0].invocation, { modelInvocable: true, userInvocable: true })
  const skill = await provider.get(rows[0])
  const source = await readFile(new URL('../downloads/paper-reading-universal.md', import.meta.url), 'utf8')
  assert.equal(skill.content, source)
  assert.equal(skill.provider, name)
  assert.equal((skill.content.match(/^## 附录 /gm) || []).length, 5)
  assert.equal(await provider.get({ name: 'other', locator: 'other' }), undefined)
  for (const locale of ['en', 'zh']) {
    const { meta } = JSON.parse(await readFile(new URL('../locale/' + locale + '.json', import.meta.url), 'utf8'))
    assert.ok(meta.title && meta.description)
    assert.equal(meta.detail, 'docs/DSH.md')
  }
})
