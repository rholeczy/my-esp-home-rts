export const DEFAULT_SHUTTER_ICON = 'blinds'

export const SHUTTER_ICONS = [
  { name: 'blinds', label: 'Shutter' },
  { name: 'weekend', label: 'Living room' },
  { name: 'bed', label: 'Bedroom' },
  { name: 'bedroom_child', label: "Kids' room" },
  { name: 'restaurant', label: 'Kitchen' },
  { name: 'dining', label: 'Dining room' },
  { name: 'bathtub', label: 'Bathroom' },
  { name: 'desk', label: 'Office' },
  { name: 'tv', label: 'TV room' },
  { name: 'local_laundry_service', label: 'Laundry' },
  { name: 'stairs', label: 'Stairs' },
  { name: 'garage', label: 'Garage' },
  { name: 'door_front', label: 'Door' },
  { name: 'balcony', label: 'Balcony' },
  { name: 'deck', label: 'Terrace' },
  { name: 'yard', label: 'Garden' },
] as const

export function iconClass(name: string | undefined) {
  return `r_${name || DEFAULT_SHUTTER_ICON}`
}
