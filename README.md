# Crater Clash

A turn-based artillery game for 2 to 4 players that runs in a phone or desktop browser. Four masked pilots, eight destructible worlds, eight weapons, special attacks and ultimates, and dragons after dark. Matches last three minutes.

## Play with friends

1. Tap **INVITE FRIENDS** and send the link.
2. Friends open the link and land in your lobby. There is no code or account.
3. You are the host: pick the world and CPU level, then tap **BATTLE!**

Empty seats are played by the CPU. If someone drops out, the CPU takes over until they come back. If the host leaves, the match ends.

You can also play the CPU, share one device, or work through the campaign.

## Controls

| | Touch | Keyboard |
| --- | --- | --- |
| Aim | Pull back anywhere, like a slingshot | Arrow keys |
| Drive | Arrow buttons | A / D |
| Weapon | Weapon button | 1 to 8, Q / E |
| Special, ultimate | Rage button | R, F |
| Fire | FIRE | Space |

On a phone, play in landscape.

## Run it

It is a static site with no build step. Serve the folder over HTTP:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`. To put it online, turn on GitHub Pages for the `main` branch, root folder. Invite links work from wherever the game is hosted, so host it somewhere your friends can reach.

## How online play works

The host's browser runs the match. Guests send their aim and fire, and draw what the host reports. Browsers connect directly to each other over WebRTC, using [PeerJS](https://peerjs.com) and its free public server to make the introduction. A direct connection means players' devices can see each other's IP addresses, so invite people you know.

## Files

- `index.html`: the whole game
- `art/`: rendered sprites and backgrounds
- `lib/`: PeerJS (MIT license)
- `tools/`: the Blender (`bpy`) scripts that made the art, kept for reference
