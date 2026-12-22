import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import test from 'node:test'
import { parseDocument } from 'yaml'
import { getYamlFieldTree, type YamlField } from '../yaml-fields.ts'
import { describeYamlFieldHint } from '../yaml-change-impact.ts'
import type { YamlPath } from '../yaml-doc.ts'

function checkField(field: YamlField, source: unknown, path: YamlPath) {
  assert.deepEqual(field.path, path)
  if (Array.isArray(source)) {
    assert.equal(field.kind, 'list')
    assert.equal(field.children.length, source.length)
    source.forEach((value, index) => checkField(field.children[index], value, [...path, index]))
  } else if (source !== null && typeof source === 'object') {
    const entries = Object.entries(source)
    assert.equal(field.kind, 'map')
    assert.equal(field.children.length, entries.length)
    for (const [key, value] of entries) {
      const child = field.children.find((candidate) => candidate.name === key)
      assert.ok(child, `Missing field ${[...path, key].join('.')}`)
      checkField(child, value, [...path, key])
    }
  } else {
    assert.equal(field.kind, 'scalar')
    assert.equal(field.value, source)
  }
}

test('the right pane represents every bundled YAML field with its source path and type', () => {
  for (const file of ['config.yaml', 'timeline.yaml', 'config.en.yaml', 'timeline.en.yaml']) {
    const text = readFileSync(new URL(`../../../../config/${file}`, import.meta.url), 'utf8')
    const doc = parseDocument(text)
    const tree = getYamlFieldTree(doc)
    const source = doc.toJS()
    assert.deepEqual(tree.children.map((child) => child.name), Object.keys(source))
    checkField(tree, source, [])
  }
})

test('fields follow user-defined keys, mixed scalar types, comments and alias references', () => {
  const doc = parseDocument('extension:\n  list: &settings [{value: false}, 0, "001", null, []]\n  a.b: *settings\n  "1": 0.5 # custom threshold\n')
  const root = getYamlFieldTree(doc).children[0]
  const [list, alias, number] = root.children
  assert.deepEqual(list.path, ['extension', 'list'])
  checkField(list, [{ value: false }, 0, '001', null, []], list.path)
  assert.equal(list.anchor, 'settings')
  assert.deepEqual(alias.path, ['extension', 'a.b'])
  assert.equal(alias.kind, 'alias')
  assert.equal(alias.value, 'settings')
  assert.deepEqual(number.path, ['extension', '1'])
  assert.equal(number.comment, 'custom threshold')
})

function findField(root: YamlField, path: YamlPath): YamlField {
  let cur: YamlField | undefined = root
  for (const seg of path) {
    cur = cur?.children.find((child) => child.path.at(-1) === seg)
  }
  assert.ok(cur, `Missing YAML field at ${path.join('.')}`)
  return cur
}

test('describeYamlFieldHint gives clear non-repetitive hints without leaking raw YAML comments', () => {
  const cfgZh = getYamlFieldTree(parseDocument(readFileSync(new URL('../../../../config/config.yaml', import.meta.url), 'utf8')))
  const cfgEn = getYamlFieldTree(parseDocument(readFileSync(new URL('../../../../config/config.en.yaml', import.meta.url), 'utf8')))
  const tlZh = getYamlFieldTree(parseDocument(readFileSync(new URL('../../../../config/timeline.yaml', import.meta.url), 'utf8')))
  const tlEn = getYamlFieldTree(parseDocument(readFileSync(new URL('../../../../config/timeline.en.yaml', import.meta.url), 'utf8')))

  // platforms.sources parent has a clear hint; individual list item cards suppress boilerplate repetition
  const sourcesZh = findField(cfgZh, ['platforms', 'sources'])
  const sourcesHintZh = describeYamlFieldHint('config.yaml', sourcesZh.path, sourcesZh.value, sourcesZh.comment, 'zh')
  assert.ok(sourcesHintZh.length > 0)
  assert.equal(sourcesHintZh.includes('采集启用的来源时'), false)
  assert.equal(sourcesHintZh.includes('更新后的来源列表'), false)
  for (const item of sourcesZh.children) {
    assert.equal(describeYamlFieldHint('config.yaml', item.path, item.value, item.comment, 'zh'), '')
  }

  const sourcesEn = findField(cfgEn, ['platforms', 'sources'])
  const sourcesHintEn = describeYamlFieldHint('config.yaml', sourcesEn.path, sourcesEn.value, sourcesEn.comment, 'en')
  assert.ok(sourcesHintEn.length > 0)
  assert.equal(sourcesHintEn.includes('updated source list'), false)
  for (const item of sourcesEn.children) {
    assert.equal(describeYamlFieldHint('config.yaml', item.path, item.value, item.comment, 'en'), '')
  }

  // RSS list entries suppress repetition, and rss.feeds[1].enabled must not echo raw "# 禁用"
  const rssFeedsZh = findField(cfgZh, ['rss', 'feeds'])
  for (const item of rssFeedsZh.children) {
    assert.equal(describeYamlFieldHint('config.yaml', item.path, item.value, item.comment, 'zh'), '')
  }
  const rssEnabled = findField(cfgZh, ['rss', 'feeds', 1, 'enabled'])
  const rssEnabledHint = describeYamlFieldHint('config.yaml', rssEnabled.path, rssEnabled.value, rssEnabled.comment, 'zh')
  assert.notEqual(rssEnabledHint, '禁用')
  assert.ok(rssEnabledHint.includes('是否启用'))

  // region_order items follow actual values without numbered emoji comments
  const region0 = findField(cfgZh, ['display', 'region_order', 0])
  const region0Hint = describeYamlFieldHint('config.yaml', region0.path, region0.value, region0.comment, 'zh')
  assert.equal(region0Hint, '新增热点区')
  assert.equal(region0Hint.includes('1️⃣'), false)

  // Self-explanatory channel/provider/batch containers suppress noisy repetition
  assert.equal(describeYamlFieldHint('config.yaml', ['notification', 'channels', 'feishu'], {}, '', 'zh'), '')
  assert.equal(describeYamlFieldHint('config.yaml', ['advanced', 'batch_size', 'feishu'], 29000, '', 'zh'), '')

  // Timeline fields must not leak commented-out YAML lines like `frequency_file: "xxx.txt"`
  const morningOnce = findField(tlZh, ['presets', 'morning_evening', 'default', 'once'])
  const morningOnceHint = describeYamlFieldHint('timeline.yaml', morningOnce.path, morningOnce.value, morningOnce.comment, 'zh')
  assert.equal(morningOnceHint.includes('frequency_file'), false)
  assert.ok(morningOnceHint.length > 0)

  const weekendPush = findField(tlZh, ['custom', 'periods', 'weekend_morning', 'push'])
  const weekendPushHint = describeYamlFieldHint('timeline.yaml', weekendPush.path, weekendPush.value, weekendPush.comment, 'zh')
  assert.equal(weekendPushHint.includes('frequency_file'), false)
  assert.ok(weekendPushHint.length > 0)

  // Timeline preset/period/day_plan headers suppress repetition; week_map uses crisp weekday labels
  assert.equal(describeYamlFieldHint('timeline.yaml', ['presets', 'morning_evening'], {}, '', 'zh'), '')
  assert.equal(describeYamlFieldHint('timeline.yaml', ['presets', 'office_hours', 'periods', 'morning_briefing'], {}, '', 'zh'), '')
  assert.equal(describeYamlFieldHint('timeline.yaml', ['presets', 'office_hours', 'day_plans', 'workday'], {}, '', 'zh'), '')
  assert.equal(describeYamlFieldHint('timeline.yaml', ['presets', 'office_hours', 'day_plans', 'workday', 'periods', 0], 'morning_briefing', '', 'zh'), '')

  const monZh = findField(tlZh, ['presets', 'always_on', 'week_map', '1'])
  assert.equal(describeYamlFieldHint('timeline.yaml', monZh.path, monZh.value, monZh.comment, 'zh'), '周一')
  const monEn = findField(tlEn, ['presets', 'always_on', 'week_map', '1'])
  assert.equal(describeYamlFieldHint('timeline.yaml', monEn.path, monEn.value, monEn.comment, 'en'), 'Monday')
})
