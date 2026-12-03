import { readFile } from 'node:fs/promises'

export const name = 'paper-reading-skill'
export const inject = ['skills']

const description = 'Read academic papers, especially computer vision and tiny object detection. Explain figures, tables, equations, experiments, presentations and reproduction plans. 支持论文精读、略读、逐图逐表、公式、组会讲稿和复现规划。'
const invocation = Object.freeze({ modelInvocable: true, userInvocable: true })
const summary = Object.freeze({
  name: 'paper-reading',
  description,
  invocation,
  source: 'bundled',
  provider: name,
})
const body = new URL('./downloads/paper-reading-universal.md', import.meta.url)
const candidate = Object.freeze({ ...summary, rank: 600, locator: 'paper-reading' })

export function apply(ctx) {
  ctx.skills.registerProvider(() => ({
    name,
    async list() {
      return [candidate]
    },
    async get(selected) {
      if (selected.name !== candidate.name || selected.locator !== candidate.locator) return undefined
      return { ...summary, content: await readFile(body, 'utf8') }
    },
  }))
}
