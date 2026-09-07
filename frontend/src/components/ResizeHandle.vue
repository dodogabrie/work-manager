<script setup lang="ts">
import { watch } from 'vue'

/* Il bordo trascinabile fra due pannelli. Con setPointerCapture il puntatore
   resta agganciato alla maniglia anche se scappa fuori: niente listener sul
   document da ripulire. Le frecce fanno la stessa cosa da tastiera. */
const width = defineModel<number>({ required: true })
const props = defineProps<{
  storageKey: string
  min: number
  max: number
  label: string
}>()

const clamp = (n: number) => Math.min(props.max, Math.max(props.min, Math.round(n)))

const saved = Number(localStorage.getItem(props.storageKey))
if (saved) width.value = clamp(saved)
watch(width, (w) => localStorage.setItem(props.storageKey, String(w)))

function start(event: PointerEvent) {
  const handle = event.currentTarget as HTMLElement
  const startX = event.clientX
  const startWidth = width.value
  handle.setPointerCapture(event.pointerId)
  const move = (e: PointerEvent) => { width.value = clamp(startWidth + e.clientX - startX) }
  const stop = () => {
    handle.removeEventListener('pointermove', move)
    handle.removeEventListener('pointerup', stop)
    handle.removeEventListener('pointercancel', stop)
  }
  handle.addEventListener('pointermove', move)
  handle.addEventListener('pointerup', stop)
  handle.addEventListener('pointercancel', stop)
}

function onKey(event: KeyboardEvent) {
  const step = event.shiftKey ? 64 : 16
  if (event.key === 'ArrowLeft') width.value = clamp(width.value - step)
  else if (event.key === 'ArrowRight') width.value = clamp(width.value + step)
  else if (event.key === 'Home') width.value = props.min
  else if (event.key === 'End') width.value = props.max
  else return
  event.preventDefault()
}
</script>

<template>
  <div
    class="handle"
    role="separator"
    aria-orientation="vertical"
    :aria-label="label"
    :aria-valuenow="width"
    :aria-valuemin="min"
    :aria-valuemax="max"
    tabindex="0"
    @pointerdown.prevent="start"
    @keydown="onKey"
  >
    <span class="line" aria-hidden="true"></span>
  </div>
</template>

<style scoped>
.handle {
  flex: none;
  align-self: stretch;
  width: 9px;
  display: flex;
  justify-content: center;
  cursor: col-resize;
  touch-action: none;   /* altrimenti lo scroll si prende il gesto */
}
/* Visibile anche da ferma: una maniglia che si scopre solo passandoci sopra
   non la trova nessuno. */
.line {
  width: 3px; margin: 6px 0; border-radius: 2px;
  background: var(--border);
  transition: background .1s;
}
.handle:hover .line, .handle:focus-visible .line { background: var(--accent); }
.handle:focus-visible { outline: none; }
</style>
