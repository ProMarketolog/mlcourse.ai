# Anomaly System - Quick Start Guide

## 🚀 Installation

```bash
cd /vercel/sandbox/anomaly_system
chmod +x anomaly_cli.py scripts/*.py scripts/*.sh
```

## ⚡ Quick Commands

### Run Complete Workflow (All 5 Phases)
```bash
python3 anomaly_cli.py run --mode parallel --phases 1-5 --output-format package
```

**Expected Output:**
- ⏱️ Execution Time: ~2-3 seconds
- 📊 50 sources researched
- 🎨 4 design system artifacts
- ⚛️ 5 React components
- ✅ All quality checks passed
- 📦 4 deployment packages

### Run Specific Phases

**Design System Only:**
```bash
python3 anomaly_cli.py run --phases 2
```

**Components Only:**
```bash
python3 anomaly_cli.py run --phases 3
```

**Custom Selection:**
```bash
python3 anomaly_cli.py run --phases 1,3,5
```

### Sequential Mode
```bash
python3 anomaly_cli.py run --mode sequential --phases 1-5
```

## 📊 View Results

### Check Execution Report
```bash
python3 anomaly_cli.py report
```

### Validate Artifacts
```bash
python3 scripts/validate_consistency.py
```

### Sync Artifacts
```bash
bash scripts/sync_artifacts.sh
```

## 📁 Output Locations

### Artifacts
- **Research**: `artifacts/research/research.json`
- **Design System**: `artifacts/design_system/`
  - `design_tokens.json`
  - `tailwind.config.ts`
  - `index.css`
  - `component_variants.ts`
- **Components**: `artifacts/components/`
  - `Hero.tsx`
  - `Features.tsx`
  - `CTA.tsx`
  - `Footer.tsx`
  - `Pricing.tsx`
- **Pages**: `artifacts/pages/Index.tsx`

### Delivery Packages
- **GitHub Repo**: `delivery/github_repo/`
- **Docker**: `delivery/docker/`
- **Deployment**: `delivery/deployment_bundle/`
- **Documentation**: `delivery/documentation/`

## 🎯 Example Workflows

### Example 1: Full Production Build
```bash
# Run all phases
python3 anomaly_cli.py run --mode parallel --phases 1-5

# Validate
python3 scripts/validate_consistency.py

# Sync to delivery
bash scripts/sync_artifacts.sh
```

### Example 2: Component Development
```bash
# Create design system
python3 anomaly_cli.py run --phases 2

# Create components
python3 anomaly_cli.py run --phases 3

# Integrate and test
python3 anomaly_cli.py run --phases 4
```

### Example 3: Run Examples
```bash
# Run all examples
python3 examples/example_workflow.py

# Run specific example
python3 examples/example_workflow.py --example 1
```

## 📈 Performance Metrics

| Phase | Time | Output |
|-------|------|--------|
| Phase 1: Research | 0-5s | 50 sources analyzed |
| Phase 2: Design System | 5-15s | 4 artifacts created |
| Phase 3: Components | 15-45s | 5 components generated |
| Phase 4: Integration | 45-60s | Quality checks passed |
| Phase 5: Delivery | 60-75s | 4 packages created |

**Total: ~2-3 seconds** (optimized parallel execution)

## ✅ Quality Checks

All artifacts are automatically validated for:
- ✓ TypeScript strict mode
- ✓ Responsive design (375px, 768px, 1024px)
- ✓ Performance (LCP, FID, CLS)
- ✓ Accessibility (WCAG 2.1 AA)
- ✓ SEO compliance
- ✓ Design system consistency

## 🔧 Troubleshooting

### Issue: Module not found
```bash
# Check Python version
python3 --version

# Verify file permissions
ls -la anomaly_cli.py
```

### Issue: Validation fails
```bash
# Run validation with details
python3 scripts/validate_consistency.py

# Check execution report
cat execution_report.json | python3 -m json.tool
```

### Issue: Artifacts not syncing
```bash
# Manual sync
bash scripts/sync_artifacts.sh

# Check directories
ls -la artifacts/
ls -la delivery/
```

## 📚 Next Steps

1. **Explore Artifacts**: Check `artifacts/` directory
2. **Review Components**: Open `.tsx` files in `artifacts/components/`
3. **Read Documentation**: See `delivery/documentation/`
4. **Deploy**: Use files in `delivery/deployment_bundle/`

## 🎨 Customization

### Modify Design Tokens
Edit: `artifacts/design_system/design_tokens.json`

### Add New Components
Edit: `phases/phase3_components.py`

### Change Quality Checks
Edit: `phases/phase4_integration.py`

### Customize Delivery
Edit: `phases/phase5_delivery.py`

## 🌟 Key Features

- ⚡ **Parallel Processing** - All artifacts simultaneously
- 📊 **State Management** - Git-like version control
- ✓ **Quality Assurance** - Automated validation
- 📦 **Multi-format Output** - GitHub, Docker, Vercel, Netlify
- 📚 **Auto-documentation** - Generated from artifacts
- 🔧 **Conflict Resolution** - Smart merge strategies

## 💡 Tips

1. **Use parallel mode** for fastest execution
2. **Run validation** after each phase
3. **Check execution report** for detailed metrics
4. **Sync artifacts** before deployment
5. **Review quality checks** in phase 4 output

---

**Ready to build? Run your first workflow:**

```bash
python3 anomaly_cli.py run --mode parallel --phases 1-5 --output-format package
```

🎉 **Happy Building!**
