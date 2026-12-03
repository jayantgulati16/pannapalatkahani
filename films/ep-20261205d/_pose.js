function poseRig(Rg, mode, t) {
  const walk = mode === 'walk', run = mode === 'run', sit = mode === 'sit';
  const f = run ? 2.3 : 1.5, ph = t * Math.PI * 2 * f;
  Rg.hips.position.y = sit ? 0.47 : 0.92 + (run ? 0.045 * Math.abs(Math.sin(ph)) : walk ? 0.02 * Math.abs(Math.sin(ph)) : 0);
  Rg.tor.rotation.x = run ? 0.3 : sit ? 0.12 : mode === 'tear' ? -0.06 : mode === 'cry' ? 0.18 : 0.04;
  for (const s of [-1, 1]) {
    const a = Math.sin(ph + (s > 0 ? 0 : Math.PI)), L = Rg.legs[s], A = Rg.arms[s];
    if (sit) { L.hj.rotation.x = -1.5; L.kj.rotation.x = 1.45; }
    else if (run || walk) { L.hj.rotation.x = -(run ? 0.8 : 0.42) * a; L.kj.rotation.x = run ? 0.25 + 1.05 * Math.max(0, -a) : 0.08 + 0.5 * Math.max(0, -a); }
    else if (mode === 'tear') { L.hj.rotation.set(s > 0 ? -0.15 : 0.12, 0, s * 0.12); L.kj.rotation.x = 0.1; }
    else { L.hj.rotation.x = s > 0 ? -0.05 : 0.04; L.kj.rotation.x = 0.04; }
    if (run) { A.sj.rotation.set(0.85 * a, 0, s * 0.12); A.ej.rotation.set(-1.35, 0, 0); }
    else if (mode === 'tear') { A.sj.rotation.set(-1.0, 0, s * 0.55); A.ej.rotation.set(-0.9, 0, -s * 0.5); }
    else if (mode === 'phone') { if (s > 0) { A.sj.rotation.set(-0.75, 0, 0.1); A.ej.rotation.set(-1.35, 0.3, 0); } else { A.sj.rotation.set(-0.5, 0, -0.1); A.ej.rotation.set(-1.4, -0.3, 0); } }
    else if (mode === 'cry') { A.sj.rotation.set(-0.9, 0, s * 0.15); A.ej.rotation.set(-2.1, 0, 0); }
    else if (mode === 'wave' && s > 0) { A.sj.rotation.set(-0.2, 0, 1.9); A.ej.rotation.set(-0.3, 0, 0.6 + 0.3 * Math.sin(t * 9)); }
    else if (sit) { A.sj.rotation.set(-0.35, 0, s * 0.1); A.ej.rotation.set(-1.0, 0, 0); }
    else { A.sj.rotation.set(walk ? 0.3 * a : 0.04, 0, s * 0.12); A.ej.rotation.set(-0.2, 0, 0); }
  }
  Rg.head.rotation.x = run ? -0.22 : sit ? 0.12 : mode === 'cry' ? 0.3 : mode === 'phone' ? 0.3 : -0.04;
}

