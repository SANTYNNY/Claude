/* MODO DESENHO 2D (estilo Champions, 07-cenarios / 09-paleta): o cenário continua montado em 3D — a câmera, as âncoras
   e as sombras dos personagens batem com ele — mas cada quadro sai com cara de cenário DESENHADO:
   1. luz em faixas (material toon de 3 tons, sem reflexo de ambiente nem brilho especular);
   2. cor chapada: filtro de pintura (Kuwahara) que apaga ruído de textura e degradê fino, deixando manchas lisas;
   3. traço castanho fino nas silhuetas e quinas (bordas de profundidade e de normal), na cor escura do próprio objeto,
      nunca preto puro, 2 px a 1080p (cenário tem traço mais fino que o personagem).
   As cascas de contorno do 3D são desligadas (o traço agora vem do passe de borda).
   Uso: const D = desenho2D(THREE, R, S, cam, W, H); ... D.render()  (no lugar de R.render(S, cam)). */
export function desenho2D(THREE, R, S, cam, W, H, op = {}) {
  const LINHA = new THREE.Color(op.linha ?? 0x3a281e), RAIO = op.raio ?? 3, FAIXAS = op.faixas ?? [0.42, 0.72, 1.0];
  // ---------- materiais: PBR → toon de 3 tons
  const g = new Uint8Array(FAIXAS.map(v => Math.round(v * 255)));
  const grad = new THREE.DataTexture(g, g.length, 1, THREE.RedFormat); grad.minFilter = grad.magFilter = THREE.NearestFilter; grad.needsUpdate = true;
  const troca = new Map();
  function toon(mt) {
    if (troca.has(mt)) return troca.get(mt);
    const n = new THREE.MeshToonMaterial({ color: mt.color.clone(), map: mt.map, gradientMap: grad, transparent: mt.transparent, opacity: mt.opacity,
      side: mt.side, alphaTest: mt.alphaTest, depthWrite: mt.depthWrite, emissive: mt.emissive ? mt.emissive.clone() : new THREE.Color(0),
      emissiveMap: mt.emissiveMap, emissiveIntensity: mt.emissiveIntensity ?? 1, alphaMap: mt.alphaMap });
    if (mt.metalness > 0.5) n.color.multiplyScalar(1.15);              // ouro/metal: cor clara chapada no lugar do reflexo
    troca.set(mt, n); return n;
  }
  S.traverse(o => {
    if (!o.isMesh) return;
    const mt = o.material;
    if (mt && mt.isMeshBasicMaterial && mt.side === THREE.BackSide && o.parent && o.parent.isMesh) { o.visible = false; o.userData.casca = true; return; }
    if (Array.isArray(mt)) o.material = mt.map(x => x.isMeshStandardMaterial ? toon(x) : x);
    else if (mt && mt.isMeshStandardMaterial) o.material = toon(mt);
  });
  S.environment = null;
  S.add(new THREE.AmbientLight(0xffffff, op.ambiente ?? 0.55));           // o reflexo de ambiente sumiu: luz chapada de preenchimento
  // ---------- passes
  const rtC = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
  const rtN = new THREE.WebGLRenderTarget(W, H); rtN.depthTexture = new THREE.DepthTexture(W, H); rtN.depthTexture.type = THREE.FloatType;
  const normal = new THREE.MeshNormalMaterial();
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({
    uniforms: { tC: { value: rtC.texture }, tN: { value: rtN.texture }, tD: { value: rtN.depthTexture }, px: { value: new THREE.Vector2(1 / W, 1 / H) },
                near: { value: 0.05 }, far: { value: 2000 }, linha: { value: LINHA }, forca: { value: op.forca ?? 0.85 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
    fragmentShader: `
      uniform sampler2D tC, tN, tD; uniform vec2 px; uniform float near, far, forca; uniform vec3 linha; varying vec2 vUv;
      float lin(vec2 uv){ float z = texture2D(tD, uv).x * 2.0 - 1.0; return 2.0 * near * far / (far + near - z * (far - near)); }
      vec3 nor(vec2 uv){ return texture2D(tN, uv).xyz * 2.0 - 1.0; }
      void main(){
        // --- Kuwahara de 4 quadrantes: média do quadrante de menor variância (mancha lisa, borda preservada)
        vec3 m[4]; vec3 s[4];
        for (int k = 0; k < 4; k++) { m[k] = vec3(0.0); s[k] = vec3(0.0); }
        for (int j = 0; j <= ${RAIO}; j++) for (int i = 0; i <= ${RAIO}; i++) {
          vec3 c0 = texture2D(tC, vUv + vec2(-float(i), -float(j)) * px).rgb; m[0] += c0; s[0] += c0 * c0;
          vec3 c1 = texture2D(tC, vUv + vec2(float(i), -float(j)) * px).rgb; m[1] += c1; s[1] += c1 * c1;
          vec3 c2 = texture2D(tC, vUv + vec2(float(i), float(j)) * px).rgb; m[2] += c2; s[2] += c2 * c2;
          vec3 c3 = texture2D(tC, vUv + vec2(-float(i), float(j)) * px).rgb; m[3] += c3; s[3] += c3 * c3;
        }
        float n = float((${RAIO} + 1) * (${RAIO} + 1)); float best = 1e9; vec3 col = vec3(0.0);
        for (int k = 0; k < 4; k++) { vec3 mu = m[k] / n; vec3 va = abs(s[k] / n - mu * mu); float v = va.r + va.g + va.b;
          if (v < best) { best = v; col = mu; } }
        vec4 c = texture2D(tC, vUv);
        // --- traço: salto de profundidade (relativo) ou de normal, em cruz de 1 px
        float d = lin(vUv); vec3 nc = nor(vUv); float e = 0.0;
        vec2 o[4]; o[0] = vec2(px.x, 0.0); o[1] = vec2(-px.x, 0.0); o[2] = vec2(0.0, px.y); o[3] = vec2(0.0, -px.y);
        for (int k = 0; k < 4; k++) {
          float dk = lin(vUv + o[k]); e = max(e, smoothstep(0.035, 0.09, abs(dk - d) / max(min(dk, d), 1e-3)));
          vec3 nk = nor(vUv + o[k]); if (length(nk) > 0.5 && length(nc) > 0.5) e = max(e, smoothstep(0.82, 0.55, dot(nk, nc)));
        }
        float a = c.a;
        // borda do recorte na camada da frente (alfa) também ganha traço
        float am = min(min(texture2D(tC, vUv + o[0]).a, texture2D(tC, vUv + o[1]).a), min(texture2D(tC, vUv + o[2]).a, texture2D(tC, vUv + o[3]).a));
        if (a > 0.5 && am < 0.5) e = 1.0;
        e *= smoothstep(600.0, 60.0, d);                                    // longe demais: sem traço (vira ruído)
        vec3 tr = mix(col * 0.38, linha, 0.45);
        col = mix(col, tr, e * forca);
        gl_FragColor = vec4(col, a);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`, depthTest: false, depthWrite: false, toneMapped: true }));
  quad.frustumCulled = false;
  const QS = new THREE.Scene(); QS.add(quad); const QC = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  function render() {
    quad.material.uniforms.near.value = cam.near; quad.material.uniforms.far.value = cam.far;
    const fundo = S.background;
    R.setRenderTarget(rtC); if (!fundo) R.setClearColor(0x000000, 0); R.clear(); R.render(S, cam);
    // passe de normal/profundidade: sem fundo, sem sprites/partículas, sem vidro transparente demais
    const esc = []; S.traverse(o => { if ((o.isSprite || o.isPoints || (o.isMesh && o.material && (o.material.transparent || o.material.alphaTest > 0))) && o.visible) { esc.push(o); o.visible = false; } });
    S.background = null; S.overrideMaterial = normal; R.setRenderTarget(rtN); R.setClearColor(0x000000, 0); R.clear(); R.render(S, cam);
    S.overrideMaterial = null; S.background = fundo; esc.forEach(o => o.visible = true);
    R.setRenderTarget(null); R.setClearColor(0x000000, 0); R.clear(); R.render(QS, QC);
  }
  return { render };
}
