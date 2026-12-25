  // ---- fit-out of the cylinder from exact parts (web/models/inside_*.glb): racks with coolers, decks on beams, refrigerant pipes, cable ladders, shafts, lift.
  // The scene keeps its logic. The new racks take the places and the count of the old ones, one deck stands on the four floors, the shafts open with the wall.
  // All of it is drawn only while the cut has reached the wall. The layout is a concept, as everything inside the cylinder.
  function attachInside() {
    const M = S.models || {}; if (!M.inside_rack || !M.inside_level || !M.inside_core) return;
    const lamp = glow(0xffe2b0, 0), LOOK = { led: ledMat, lamp, floor: mat(0x878e91, { roughness: 0.72 }), paint: mat(0xdde0dd, { roughness: 0.55 }), rack: mat(0x191d21, { roughness: 0.5, metalness: 0.2 }), server: mat(0x2c343c, { roughness: 0.55, metalness: 0.2 }), cooler: mat(0xc4cacc, { roughness: 0.55 }), fan: mat(0x1e2226, { roughness: 0.6 }),
      copper: mat(0xb9733a, { roughness: 0.42, metalness: 0.55 }), galvanized: mat(0x9aa2a6, { roughness: 0.55, metalness: 0.35 }), stainless: mat(0xb7bdc0, { roughness: 0.4, metalness: 0.5 }), steel: mat(0x7d858a, { roughness: 0.5, metalness: 0.4 }), cable: mat(0x14171a, { roughness: 0.75 }), shaft: mat(0xd2d6d4, { roughness: 0.6 }), curb: mat(0xd2d6d4, { roughness: 0.6 }), panel: mat(0x868e93, { roughness: 0.6 }), grating: mat(0x4d5559, { roughness: 0.75 }),
      yellow: mat(0xe3a81a, { roughness: 0.55 }), red: mat(0xb3261e, { roughness: 0.5 }), blue: mat(0x24539b, { roughness: 0.5 }) };
    // one mesh per material in each file; the same mesh in all its places is one draw call
    const all = [], put = (model, matrices, n, own = {}) => { model.updateMatrixWorld(true); model.traverse(o => { if (!o.isMesh) return; const r = o.material.name, m = new THREE.InstancedMesh(o.geometry.clone().applyMatrix4(o.matrixWorld), own[r] || LOOK[r] || o.material, n);
      if (matrices.isInstancedBufferAttribute) m.instanceMatrix = matrices; else matrices.forEach((q, i) => m.setMatrixAt(i, q)); m.frustumCulled = false; m.receiveShadow = r !== "led" && r !== "lamp"; m.castShadow = /floor|paint|copper|galvanized|shaft|red/.test(r) || (r === "cooler" && model !== M.inside_rack); m.visible = false; cabin.add(m); all.push(m); }); return all.slice(); };
    const walls = {}; ["shaft", "stainless", "paint"].forEach(r => { walls[r] = LOOK[r].clone(); walls[r].side = THREE.DoubleSide; CUTM.push(walls[r]); });                     // walls and doors of the shafts: the cut that opens the cylinder opens them too
    const NR = put(M.inside_rack, racks.instanceMatrix, RK.length); put(M.inside_level, levelZ.map(z => new THREE.Matrix4().makeTranslation(0, z, 0)), levelZ.length); put(M.inside_core, [new THREE.Matrix4()], 1, walls);
    // the old boxes stay for their count and their shadow: twelve triangles do for that
    leds.visible = false; floors.forEach(f => { f.visible = false; }); racks.receiveShadow = false; racks.material = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false });
    const draw0 = film.draw; film.draw = t => { draw0(t); const open = CUTM[0].clippingPlanes.length > 0 && cut.constant < CAB.r + 0.2; all.forEach(m => { m.visible = open; }); NR.forEach(m => { m.count = racks.count; m.visible = open && racks.count > 0; }); lamp.emissiveIntensity = 0.75 * ledMat.emissiveIntensity; };
  }
