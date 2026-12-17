// Fork-specific pacing; applied to the shared registry so client and server agree.
export const GARDEN_PACING = Object.freeze({ cropTimeScale: 0.25 });

export const GARDEN_CROPS = {
  carrot: { name: 'Golden Carrot', hue: '#ddb24b', seed: 4, sell: 7 },
  strawberry: { name: 'Wild Strawberry', hue: '#b44e57', seed: 70, sell: 65 },
  lavender: { name: 'Garden Sage', hue: '#91a882', seed: 110, sell: 170 },
  savory: { name: 'Rosemary', hue: '#718873', seed: 55, sell: 60 },
  rose: { name: 'Damask Rose', hue: '#c27c89', seed: 110, sell: 165 },
  wheat: { name: 'Heirloom Wheat', hue: '#c6ad68', seed: 2, sell: 3 },
};
