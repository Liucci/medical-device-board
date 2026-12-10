
import { API_BASE_URL } from "../api/client/apiClient"

const WS_URL = API_BASE_URL.replace(/^http/, "ws") + "/ws"
const PING_INTERVAL = 30_000
const PONG_TIMEOUT = 10_000
const INITIAL_RECONNECT_DELAY = 1_000
const MAX_RECONNECT_DELAY = 30_000
const STABLE_CONNECTION_TIME = 30_000

export interface WebSocketController {
  close: () => void
  reconnect: () => void
  isConnected: () => boolean
}

export function connectWebSocket(
  onCreateDevice: () => void,
  onDeleteDevice: () => void,
  onUpdateDevice: () => void,
  onMoveDevice: () => void,
  onUpdateWard: () => void,
  onUpdateRoom: () => void,
  onUpdateStockArea: () => void,
  onCreateInspection: () => void,
  onUpdateHospitalSetting: () => void,
  onUpdateAnnouncement: () => void,
  onUpdateDeviceType: () => void,
  onUpdateDeviceModel: () => void,
  onUpdateMaintenanceType: () => void,
  onUpdateInfectionType: () => void,
  onUpdateRoomInfection: () => void,
  onReconnected: () => void = () => {}
): WebSocketController {
  console.log("connectWebSocket")
  let socket: WebSocket | null = null
  let reconnectTimer: ReturnType<typeof setTimeout> | null = null
  let pingTimer: ReturnType<typeof setInterval> | null = null
  let pongTimer: ReturnType<typeof setTimeout> | null = null
  let stableTimer: ReturnType<typeof setTimeout> | null = null
  let reconnectAttempts = 0
  let hasConnected = false
  let manuallyClosed = false
  let reconnectInProgress = false
  let notifyOnNextOpen = false

  const clearHeartbeat = () => {
    if (pingTimer) clearInterval(pingTimer)
    if (pongTimer) clearTimeout(pongTimer)
    if (stableTimer) clearTimeout(stableTimer)
    pingTimer = null
    pongTimer = null
    stableTimer = null
  }

  const sendPing = (ws: WebSocket) => {
    if (ws.readyState !== WebSocket.OPEN) return
    ws.send(JSON.stringify({ type: "ping" }))
    pongTimer = setTimeout(() => {
      if (socket !== ws || ws.readyState !== WebSocket.OPEN) return
      console.log("[WebSocket] Pong timeout")
      ws.close()
    }, PONG_TIMEOUT)
  }

  const startHeartbeat = (ws: WebSocket) => {
    clearHeartbeat()
    pingTimer = setInterval(() => sendPing(ws), PING_INTERVAL)
  }

  const scheduleReconnect = () => {
    if (manuallyClosed || reconnectTimer) return
    const delay = Math.min(INITIAL_RECONNECT_DELAY * 2 ** reconnectAttempts, MAX_RECONNECT_DELAY)
    reconnectAttempts = Math.min(reconnectAttempts + 1, 5)
    console.log(`[WebSocket] ${delay / 1000}秒後に再接続します`)
    reconnectTimer = setTimeout(() => {
      reconnectTimer = null
      connect()
    }, delay)
  }

  const connect = () => {
    if (manuallyClosed) return
    if (socket && (socket.readyState === WebSocket.OPEN || socket.readyState === WebSocket.CONNECTING)) return

    const ws = new WebSocket(WS_URL)
    socket = ws

    ws.onopen = () => {
      if (socket !== ws) return
      console.log("[WebSocket] 接続確立")
      const shouldNotify = hasConnected || notifyOnNextOpen
      hasConnected = true
      notifyOnNextOpen = false
      reconnectInProgress = false
      startHeartbeat(ws)
      stableTimer = setTimeout(() => {
        if (socket === ws && ws.readyState === WebSocket.OPEN) reconnectAttempts = 0
      }, STABLE_CONNECTION_TIME)
      if (shouldNotify) onReconnected()
    }

    ws.onmessage = (event) => {
      if (socket !== ws) return
      let message: unknown
      try {
        message = JSON.parse(event.data)
      } catch (error) {
        console.error("[WebSocket] メッセージの解析に失敗しました", error)
        return
      }
      if (!message || typeof message !== "object" || !("type" in message)) return
      const type = message.type
      if (type === "pong") {
        if (pongTimer) clearTimeout(pongTimer)
        pongTimer = null
        return
      }
      switch (type) {
        case "create_device":
          console.log("[WebSocket] create_device を検知")
          onCreateDevice()
          break
        case "delete_device":
          console.log("[WebSocket] delete_device を検知")
          onDeleteDevice()
          break
        case "update_device":
          console.log("[WebSocket] update_device を検知")
          onUpdateDevice()
          break
        case "move_device":
          console.log("[WebSocket] move_device を検知")
          onMoveDevice()
          break
        case "update_ward":
          console.log("[WebSocket] update_ward を検知")
          onUpdateWard()
          break
        case "update_room":
          console.log("[WebSocket] update_room を検知")
          onUpdateRoom()
          break
        case "update_stock_area":
          console.log("[WebSocket] update_stock_area を検知")
          onUpdateStockArea()
          break
        case "create_inspection":
          console.log("[WebSocket] create_inspection を検知")
          onCreateInspection()
          break
        case "update_hospital_setting":
          console.log("[WebSocket] update_hospital_setting を検知")
          onUpdateHospitalSetting()
          break
        case "update_announcement":
          console.log("[WebSocket] update_announcement を検知")
          onUpdateAnnouncement()
          break
        case "update_device_type":
          console.log("[WebSocket] update_device_type を検知")
          onUpdateDeviceType()
          break
        case "update_device_model":
          console.log("[WebSocket] update_device_model を検知")
          onUpdateDeviceModel()
          break
        case "update_maintenance_type":
          console.log("[WebSocket] update_maintenance_type を検知")
          onUpdateMaintenanceType()
          break
        case "update_infection_type":
          console.log("[WebSocket] update_infection_type を検知")
          onUpdateInfectionType()
          break
        case "update_room_infection":
          console.log("[WebSocket] update_room_infection を検知")
          onUpdateRoomInfection()
          break
      }
    }

    ws.onerror = (error) => {
      console.error("[WebSocket] 接続エラー", error)
    }

    ws.onclose = () => {
      if (socket !== ws) return
      console.log("[WebSocket] 接続終了")
      clearHeartbeat()
      reconnectInProgress = false
      scheduleReconnect()
    }
  }

  connect()

  return {
    close: () => {
      manuallyClosed = true
      reconnectInProgress = false
      notifyOnNextOpen = false
      if (reconnectTimer) clearTimeout(reconnectTimer)
      reconnectTimer = null
      clearHeartbeat()
      const ws = socket
      socket = null
      if (ws && ws.readyState !== WebSocket.CLOSED) ws.close()
    },
    reconnect: () => {
      if (manuallyClosed || reconnectInProgress) return
      if (reconnectTimer) clearTimeout(reconnectTimer)
      reconnectTimer = null
      clearHeartbeat()
      const previousSocket = socket
      socket = null
      reconnectInProgress = true
      notifyOnNextOpen = true
      if (previousSocket && previousSocket.readyState !== WebSocket.CLOSED) previousSocket.close()
      connect()
    },
    isConnected: () => socket?.readyState === WebSocket.OPEN
  }
}
