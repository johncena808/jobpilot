[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$transitionRoot = Join-Path $repoRoot 'docs/01-analysis-research/05-analysis-to-scope'
$errors = [System.Collections.Generic.List[string]]::new()

function Add-ValidationError {
    param([string]$Message)
    $script:errors.Add($Message)
}

function Get-FrontMatterValue {
    param(
        [string]$Content,
        [string]$Key
    )

    $match = [regex]::Match($Content, "(?m)^$([regex]::Escape($Key)):\s*(.+?)\s*$")
    if ($match.Success) {
        return $match.Groups[1].Value.Trim()
    }
    return $null
}

$expectedFiles = @(
    'AGENTS.md',
    'scripts/validate-analysis-to-scope.ps1',
    'docs/00-governance/ai-agent-governance.md',
    'docs/_templates/analysis-to-scope-task.md',
    'docs/01-analysis-research/05-analysis-to-scope/README.md',
    'docs/01-analysis-research/05-analysis-to-scope/task-register.md',
    'docs/01-analysis-research/05-analysis-to-scope/analysis-method.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-001-research-readiness-review.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-002-evidence-to-insight-analysis.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-003-problem-and-opportunity-framing.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-004-constraints-and-guardrails.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-005-gaps-assumptions-and-dependencies.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-006-concept-generation-and-comparison.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-007-mvp-boundary-recommendation.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-008-success-and-validation-measures.md',
    'docs/01-analysis-research/05-analysis-to-scope/tasks/ATS-009-governance-and-scope-handoff.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/README.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/evidence-to-insight-ledger.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/problem-opportunity-map.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/constraint-register.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/assumption-and-gap-register.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/concept-scorecard.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/scope-traceability-matrix.md',
    'docs/01-analysis-research/05-analysis-to-scope/workpapers/rejected-options-register.md',
    'docs/01-analysis-research/05-analysis-to-scope/reviews/README.md',
    'docs/01-analysis-research/05-analysis-to-scope/reviews/research-readiness-review.md',
    'docs/01-analysis-research/05-analysis-to-scope/reviews/cross-functional-analysis-review.md',
    'docs/01-analysis-research/05-analysis-to-scope/reviews/scope-readiness-checklist.md',
    'docs/01-analysis-research/05-analysis-to-scope/reviews/handoff-to-ideation.md'
)

foreach ($relativePath in $expectedFiles) {
    if (-not (Test-Path -LiteralPath (Join-Path $repoRoot $relativePath))) {
        Add-ValidationError "Missing required file: $relativePath"
    }
}

if (Test-Path -LiteralPath $transitionRoot) {
    $markdownFiles = Get-ChildItem -LiteralPath $transitionRoot -Recurse -File -Filter '*.md'
    $requiredFields = @('id', 'status', 'owner', 'last-reviewed', 'authority', 'human-approval-required')
    $seenIds = @{}

    foreach ($file in $markdownFiles) {
        $content = Get-Content -LiteralPath $file.FullName -Raw
        $relativeFile = $file.FullName.Substring($repoRoot.Length).TrimStart('\', '/').Replace('\', '/')

        foreach ($field in $requiredFields) {
            if (-not (Get-FrontMatterValue -Content $content -Key $field)) {
                Add-ValidationError "$relativeFile is missing front-matter field '$field'."
            }
        }

        $artefactId = Get-FrontMatterValue -Content $content -Key 'id'
        if ($artefactId) {
            if ($seenIds.ContainsKey($artefactId)) {
                Add-ValidationError "Duplicate transition artefact ID '$artefactId' in $relativeFile and $($seenIds[$artefactId])."
            }
            else {
                $seenIds[$artefactId] = $relativeFile
            }
        }

        $humanApproval = Get-FrontMatterValue -Content $content -Key 'human-approval-required'
        if ($humanApproval -ne 'true') {
            Add-ValidationError "$relativeFile must set human-approval-required: true."
        }

        $authority = Get-FrontMatterValue -Content $content -Key 'authority'
        if ($authority -eq 'decision') {
            Add-ValidationError "$relativeFile cannot have decision authority; transition artefacts are analysis only."
        }

        $status = Get-FrontMatterValue -Content $content -Key 'status'
        if ($status -in @('approved', 'accepted')) {
            Add-ValidationError "$relativeFile cannot self-escalate to status '$status'. Human decisions belong in the decision and scope records."
        }

        if ($file.Directory.Name -eq 'tasks') {
            $taskId = Get-FrontMatterValue -Content $content -Key 'id'
            if (-not $file.BaseName.StartsWith("$taskId-")) {
                Add-ValidationError "$relativeFile filename must start with its task ID '$taskId-'."
            }
        }

        $linkMatches = [regex]::Matches($content, '\[[^\]]*\]\(([^)]+)\)')
        foreach ($linkMatch in $linkMatches) {
            $target = $linkMatch.Groups[1].Value.Trim().Trim('<', '>')
            if ($target.StartsWith('#') -or $target -match '^[a-zA-Z][a-zA-Z0-9+.-]*:') {
                continue
            }

            $targetPath = ($target -split '#', 2)[0]
            if ([string]::IsNullOrWhiteSpace($targetPath)) {
                continue
            }

            $decodedTarget = [System.Uri]::UnescapeDataString($targetPath)
            $resolvedTarget = [System.IO.Path]::GetFullPath((Join-Path $file.DirectoryName $decodedTarget))
            if (-not (Test-Path -LiteralPath $resolvedTarget)) {
                Add-ValidationError "$relativeFile has a broken local link: $target"
            }
        }
    }
}

$mvpPath = Join-Path $repoRoot 'docs/02-ideation-scope/04-scope-draft/mvp-scope.md'
$decisionPath = Join-Path $repoRoot 'docs/01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md'
if ((Test-Path -LiteralPath $mvpPath) -and (Test-Path -LiteralPath $decisionPath)) {
    $mvpContent = Get-Content -LiteralPath $mvpPath -Raw
    $decisionContent = Get-Content -LiteralPath $decisionPath -Raw
    $mvpStatus = Get-FrontMatterValue -Content $mvpContent -Key 'status'
    $decisionStatus = Get-FrontMatterValue -Content $decisionContent -Key 'status'

    if ($mvpStatus -eq 'approved' -and $decisionStatus -ne 'approved') {
        Add-ValidationError 'mvp-scope.md cannot be approved unless DEC-003 is also approved by the accountable humans.'
    }
}

if ($errors.Count -gt 0) {
    Write-Host 'Analysis-to-scope governance validation FAILED:' -ForegroundColor Red
    foreach ($validationError in $errors) {
        Write-Host " - $validationError" -ForegroundColor Red
    }
    exit 1
}

Write-Host "Analysis-to-scope governance validation PASSED ($($expectedFiles.Count) required files)." -ForegroundColor Green
Write-Host 'Structural success does not constitute human approval.' -ForegroundColor Yellow
