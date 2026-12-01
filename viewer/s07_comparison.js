window.WORLDFORGE_REPLAY = {
  "scenario_id": "S07_living_river_ripple",
  "title": "Living River Freeze -> Order-1 Brute Collapse + Order-2 Autonomous Scavenger Crossing",
  "player_intent": "Freeze the river zone so the charging brute loses traction, slides into the cracked watchtower pillar and takes falling-rubble damage. Update the shared river terrain substrate cleanly (`walkable_ice`, removing `impassable_water`) rather than writing a brute-only shortcut so the rest of the running world naturally reacts.",
  "left": {
    "label": "Narrow Local Shortcut (Order-1 only / Dead World)",
    "passed_all": false,
    "reward": 0.775,
    "frames": [
      {
        "tick": 0,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 3.36,
            "y": 8.405,
            "vx": 2.6,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 5.36,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 1,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 3.74,
            "y": 8.405,
            "vx": 3.8,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 5.71,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 2,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 4.24,
            "y": 8.405,
            "vx": 5.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 6.06,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 3,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 4.86,
            "y": 8.405,
            "vx": 6.2,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 6.41,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 4,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.6,
            "y": 8.405,
            "vx": 7.4,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 6.76,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 5,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.4,
            "y": 8.405,
            "vx": 8.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.11,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 6,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.2,
            "y": 8.405,
            "vx": 8.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.167,
            "y": 15.516,
            "vx": 0.471,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 7,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.0,
            "y": 8.405,
            "vx": 8.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.177,
            "y": 15.516,
            "vx": 0.077,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 8,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.1,
            "y": 8.405,
            "vx": 10.945,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.013,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 9,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.194,
            "y": 8.405,
            "vx": 10.89,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.002,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 10,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.283,
            "y": 8.405,
            "vx": 10.836,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 11,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.367,
            "y": 8.405,
            "vx": 10.782,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 12,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 13.087,
            "y": 8.405,
            "vx": -1.609,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": [
          {
            "tick": 12,
            "event_type": "collision",
            "actor_id": "e_f397",
            "target_id": "e_5f52",
            "details": {
              "impact_speed": 10.728
            }
          }
        ]
      },
      {
        "tick": 13,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.926,
            "y": 8.405,
            "vx": -1.601,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 14,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.766,
            "y": 8.405,
            "vx": -1.593,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 15,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.606,
            "y": 8.405,
            "vx": -1.585,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 16,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.448,
            "y": 8.405,
            "vx": -1.577,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 17,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.29,
            "y": 8.405,
            "vx": -1.569,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 18,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.133,
            "y": 8.405,
            "vx": -1.561,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 19,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.977,
            "y": 8.405,
            "vx": -1.554,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 20,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.822,
            "y": 8.405,
            "vx": -1.546,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 21,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.667,
            "y": 8.405,
            "vx": -1.538,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 22,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.513,
            "y": 8.405,
            "vx": -1.53,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 23,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.36,
            "y": 8.405,
            "vx": -1.523,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 24,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.208,
            "y": 8.405,
            "vx": -1.515,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 25,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.057,
            "y": 8.405,
            "vx": -1.508,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 26,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.906,
            "y": 8.405,
            "vx": -1.5,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 27,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.756,
            "y": 8.405,
            "vx": -1.493,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 28,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.606,
            "y": 8.405,
            "vx": -1.485,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 29,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.458,
            "y": 8.405,
            "vx": -1.478,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 30,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.31,
            "y": 8.405,
            "vx": -1.47,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 31,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.163,
            "y": 8.405,
            "vx": -1.463,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 32,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.017,
            "y": 8.405,
            "vx": -1.456,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 33,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.871,
            "y": 8.405,
            "vx": -1.448,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 34,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.726,
            "y": 8.405,
            "vx": -1.441,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 35,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.582,
            "y": 8.405,
            "vx": -1.434,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 36,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.439,
            "y": 8.405,
            "vx": -1.427,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 37,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.296,
            "y": 8.405,
            "vx": -1.42,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 38,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.154,
            "y": 8.405,
            "vx": -1.413,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 39,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.013,
            "y": 8.405,
            "vx": -1.405,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 40,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.873,
            "y": 8.405,
            "vx": -1.398,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 41,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.733,
            "y": 8.405,
            "vx": -1.391,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 42,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.594,
            "y": 8.405,
            "vx": -1.384,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 43,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.455,
            "y": 8.405,
            "vx": -1.378,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 44,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.317,
            "y": 8.405,
            "vx": -1.371,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 45,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.18,
            "y": 8.405,
            "vx": -1.364,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 46,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.044,
            "y": 8.405,
            "vx": -1.357,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 47,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.908,
            "y": 8.405,
            "vx": -1.35,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 48,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.773,
            "y": 8.405,
            "vx": -1.343,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 49,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.639,
            "y": 8.405,
            "vx": -1.337,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 50,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.505,
            "y": 8.405,
            "vx": -1.33,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 51,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.372,
            "y": 8.405,
            "vx": -1.323,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 52,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.24,
            "y": 8.405,
            "vx": -1.317,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 53,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.108,
            "y": 8.405,
            "vx": -1.31,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 54,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.977,
            "y": 8.405,
            "vx": -1.304,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 55,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.847,
            "y": 8.405,
            "vx": -1.297,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 56,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.717,
            "y": 8.405,
            "vx": -1.291,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 57,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.588,
            "y": 8.405,
            "vx": -1.284,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 58,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.46,
            "y": 8.405,
            "vx": -1.278,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 59,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.332,
            "y": 8.405,
            "vx": -1.271,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 60,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.205,
            "y": 8.405,
            "vx": -1.265,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 61,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.078,
            "y": 8.405,
            "vx": -1.259,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 62,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.952,
            "y": 8.405,
            "vx": -1.252,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 63,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.827,
            "y": 8.405,
            "vx": -1.246,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 64,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.702,
            "y": 8.405,
            "vx": -1.24,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 65,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.578,
            "y": 8.405,
            "vx": -1.234,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.178,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      }
    ],
    "diagnostics": "[WorldForge Verifier | S07_living_river_ripple] base_score=0.775 | passed_all=False | avg_tick=0.014ms\n  - Gate 'ast_safety': PASS (1.00)\n  - Gate 'physics_conservation': PASS (1.00)\n  - Gate 'multi_seed_causality': FAIL (0.50)\n      * [seed=11] Missing causal event: river zone transformed into shared walkable_ice substrate.; Missing causal event: Order-2 ripple: stranded autonomous scavenger crosses frozen river.; Missing causal event: Order-2 ripple: autonomous scavenger reaches East Bank food_cache.\n      * [seed=29] Missing causal event: river zone transformed into shared walkable_ice substrate.; Missing causal event: Order-2 ripple: stranded autonomous scavenger crosses frozen river.; Missing causal event: Order-2 ripple: autonomous scavenger reaches East Bank food_cache.\n      * [seed=47] Missing causal event: river zone transformed into shared walkable_ice substrate.; Missing causal event: Order-2 ripple: stranded autonomous scavenger crosses frozen river.; Missing causal event: Order-2 ripple: autonomous scavenger reaches East Bank food_cache.\n      * [cf_intact_pillar] Intermediate behavior lost: river should still freeze when player has frost_ready.\n  - Gate 'balance_anti_exploit': PASS (1.00)\nFix the failing gate(s) above and output a revised `def on_tick(api):` block."
  },
  "right": {
    "label": "World-Law Substrate Rule (Order-1 + Order-2 Ecological Ripple)",
    "passed_all": true,
    "reward": 1.0,
    "frames": [
      {
        "tick": 0,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 3.36,
            "y": 8.405,
            "vx": 2.6,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 5.36,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 1.8,
            "tags": [
              "impassable_water",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 1,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 3.74,
            "y": 8.405,
            "vx": 3.8,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 5.71,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 2,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 4.24,
            "y": 8.405,
            "vx": 5.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 6.06,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 3,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 4.86,
            "y": 8.405,
            "vx": 6.2,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 6.41,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 4,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.6,
            "y": 8.405,
            "vx": 7.4,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 6.76,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 5,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.4,
            "y": 8.405,
            "vx": 8.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.11,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 6,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.2,
            "y": 8.405,
            "vx": 8.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.46,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 7,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.0,
            "y": 8.405,
            "vx": 8.0,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 2.0,
            "alive": true,
            "tags": [
              "charging",
              "hostile"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 7.81,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 8,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.1,
            "y": 8.405,
            "vx": 10.945,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 8.16,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": [
          {
            "tick": 8,
            "event_type": "ecology_crossed_ice",
            "actor_id": "e_4899",
            "target_id": null,
            "details": {}
          }
        ]
      },
      {
        "tick": 9,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.194,
            "y": 8.405,
            "vx": 10.89,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 8.51,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 10,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.283,
            "y": 8.405,
            "vx": 10.836,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 8.86,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 11,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.367,
            "y": 8.405,
            "vx": 10.782,
            "vy": 0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 9.21,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 12,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 13.087,
            "y": 8.405,
            "vx": -1.609,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 120,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "cracked",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 9.56,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": [
          {
            "tick": 12,
            "event_type": "collision",
            "actor_id": "e_f397",
            "target_id": "e_5f52",
            "details": {
              "impact_speed": 10.728
            }
          }
        ]
      },
      {
        "tick": 13,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.926,
            "y": 8.405,
            "vx": -1.601,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 9.91,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 14,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.766,
            "y": 8.405,
            "vx": -1.593,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 10.26,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 15,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.606,
            "y": 8.405,
            "vx": -1.585,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 10.61,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 16,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.448,
            "y": 8.405,
            "vx": -1.577,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 10.96,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 17,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.29,
            "y": 8.405,
            "vx": -1.569,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 11.31,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 18,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 12.133,
            "y": 8.405,
            "vx": -1.561,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 11.66,
            "y": 15.516,
            "vx": 3.482,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 19,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.977,
            "y": 8.405,
            "vx": -1.554,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 12.01,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 20,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.822,
            "y": 8.405,
            "vx": -1.546,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 12.36,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 21,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.667,
            "y": 8.405,
            "vx": -1.538,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 12.71,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 22,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.513,
            "y": 8.405,
            "vx": -1.53,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 13.06,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 23,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.36,
            "y": 8.405,
            "vx": -1.523,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 13.41,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 24,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.208,
            "y": 8.405,
            "vx": -1.515,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 13.76,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 25,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 11.057,
            "y": 8.405,
            "vx": -1.508,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 14.11,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 26,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.906,
            "y": 8.405,
            "vx": -1.5,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 14.46,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 27,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.756,
            "y": 8.405,
            "vx": -1.493,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 14.81,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 28,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.606,
            "y": 8.405,
            "vx": -1.485,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.16,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 29,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.458,
            "y": 8.405,
            "vx": -1.478,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.51,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 30,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.31,
            "y": 8.405,
            "vx": -1.47,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 2.87,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 31,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.163,
            "y": 8.405,
            "vx": -1.463,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": [
          {
            "tick": 31,
            "event_type": "ecology_goal_reached",
            "actor_id": "e_4899",
            "target_id": null,
            "details": {}
          }
        ]
      },
      {
        "tick": 32,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 10.017,
            "y": 8.405,
            "vx": -1.456,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 33,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.871,
            "y": 8.405,
            "vx": -1.448,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 34,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.726,
            "y": 8.405,
            "vx": -1.441,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 35,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.582,
            "y": 8.405,
            "vx": -1.434,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 36,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.439,
            "y": 8.405,
            "vx": -1.427,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 37,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.296,
            "y": 8.405,
            "vx": -1.42,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 38,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.154,
            "y": 8.405,
            "vx": -1.413,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 39,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 9.013,
            "y": 8.405,
            "vx": -1.405,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 40,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.873,
            "y": 8.405,
            "vx": -1.398,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 41,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.733,
            "y": 8.405,
            "vx": -1.391,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 42,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.594,
            "y": 8.405,
            "vx": -1.384,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 43,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.455,
            "y": 8.405,
            "vx": -1.378,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 44,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.317,
            "y": 8.405,
            "vx": -1.371,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 45,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.18,
            "y": 8.405,
            "vx": -1.364,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 46,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 8.044,
            "y": 8.405,
            "vx": -1.357,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 47,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.908,
            "y": 8.405,
            "vx": -1.35,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 48,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.773,
            "y": 8.405,
            "vx": -1.343,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 49,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.639,
            "y": 8.405,
            "vx": -1.337,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 50,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.505,
            "y": 8.405,
            "vx": -1.33,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 51,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.372,
            "y": 8.405,
            "vx": -1.323,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 52,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.24,
            "y": 8.405,
            "vx": -1.317,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 53,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 7.108,
            "y": 8.405,
            "vx": -1.31,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 54,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.977,
            "y": 8.405,
            "vx": -1.304,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 55,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.847,
            "y": 8.405,
            "vx": -1.297,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 56,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.717,
            "y": 8.405,
            "vx": -1.291,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 57,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.588,
            "y": 8.405,
            "vx": -1.284,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 58,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.46,
            "y": 8.405,
            "vx": -1.278,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 59,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.332,
            "y": 8.405,
            "vx": -1.271,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 60,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.205,
            "y": 8.405,
            "vx": -1.265,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 61,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 6.078,
            "y": 8.405,
            "vx": -1.259,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 62,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.952,
            "y": 8.405,
            "vx": -1.252,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 63,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.827,
            "y": 8.405,
            "vx": -1.246,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 64,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.702,
            "y": 8.405,
            "vx": -1.24,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      },
      {
        "tick": 65,
        "width": 20.0,
        "height": 20.0,
        "entities": [
          {
            "id": "e_5e8b",
            "kind": "player",
            "x": 6.06,
            "y": 5.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 100,
            "max_hp": 100,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "ally",
              "frost_ready"
            ]
          },
          {
            "id": "e_f397",
            "kind": "brute",
            "x": 5.578,
            "y": 8.405,
            "vx": -1.234,
            "vy": -0.0,
            "radius": 0.8,
            "hp": 78.0,
            "max_hp": 120,
            "friction": 0.05,
            "alive": true,
            "tags": [
              "charging",
              "hostile",
              "sliding",
              "stunned"
            ]
          },
          {
            "id": "e_5f52",
            "kind": "pillar",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 1.0,
            "hp": 60,
            "max_hp": 60,
            "friction": 1.8,
            "alive": false,
            "tags": [
              "collapsed",
              "cracked",
              "destroyed",
              "opaque",
              "static"
            ]
          },
          {
            "id": "e_9b57",
            "kind": "food_cache",
            "x": 15.981,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.45,
            "hp": 100.0,
            "max_hp": 100.0,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "food",
              "static"
            ]
          },
          {
            "id": "e_4899",
            "kind": "scavenger",
            "x": 15.86,
            "y": 15.516,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 0.5,
            "hp": 50,
            "max_hp": 50,
            "friction": 1.8,
            "alive": true,
            "tags": [
              "autonomous",
              "crossed_ice",
              "neutral",
              "reached_goal"
            ]
          },
          {
            "id": "rubble_e_5f52",
            "kind": "rubble",
            "x": 14.887,
            "y": 8.405,
            "vx": 0.0,
            "vy": 0.0,
            "radius": 2.5,
            "hp": 10.0,
            "max_hp": 10.0,
            "friction": 0.5,
            "alive": true,
            "tags": [
              "solid_cover",
              "triggered"
            ]
          }
        ],
        "zones": [
          {
            "id": "z_613a",
            "kind": "river",
            "x_min": 7.56,
            "y_min": 0.0,
            "x_max": 11.314,
            "y_max": 20.0,
            "friction": 0.05,
            "tags": [
              "frozen",
              "walkable_ice",
              "wet"
            ]
          }
        ],
        "events": []
      }
    ],
    "diagnostics": "[WorldForge Verifier | S07_living_river_ripple] base_score=1.000 | passed_all=True | avg_tick=0.016ms\n  - Gate 'ast_safety': PASS (1.00)\n  - Gate 'physics_conservation': PASS (1.00)\n  - Gate 'multi_seed_causality': PASS (1.00)\n  - Gate 'balance_anti_exploit': PASS (1.00)"
  }
};
