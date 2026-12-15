export type ShutterAction = 'up' | 'down' | 'my'

export type ShutterPayload = { id: number; name: string; icon: string }

export type Shutter = ShutterPayload

export type PendingCommand = { id: number; action: ShutterAction }
