<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-event-webinar-lead-funnel.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-event-webinar-lead-funnel'
)

$ErrorActionPreference = 'Stop'
$SkillId = '171'
$SkillSlug = 'mkt-event-webinar-lead-funnel'
$RepoUrl = 'https://github.com/vbc-official/mkt-event-webinar-lead-funnel.git'

$RequiredInputs = @(
    @{ Field = 'Chủ đề & Diễn giả'; Detail = 'Tên chủ đề hội thảo, giá trị cốt lõi người tham dự nhận được, thông tin diễn giả và thời gian tổ chức.' },
    @{ Field = 'Sản phẩm/Giải pháp chuyển đổi'; Detail = 'Sản phẩm/gói dịch vụ hoặc lịch hẹn tư vấn 1-1 sẽ giới thiệu ở cuối buổi.' },
    @{ Field = 'Kênh mời & Công cụ tổ chức'; Detail = 'Zoom/Google Meet/Livestream kín hay Offline; kênh nhắc lịch (Email, Zalo OA, SMS).' },
    @{ Field = 'Ưu đãi riêng cho người tham dự'; Detail = 'Quà tặng tải về, mã giảm giá có thời hạn hoặc suất đánh giá miễn phí.' }
)
$Checklist = @(
    'Nội dung hoàn chỉnh cho Trang đăng ký (Landing Page) và 3 mẫu bài/Ads mời tham dự.',
    'Chuỗi tin nhắn/Email Nhắc lịch trước sự kiện (T-0, T-24h, T-2h, T-15m).',
    'Kịch bản Run-of-Show 60-90 phút và Cấu trúc Slide trình bày chuẩn chuyển đổi.',
    'Chuỗi Follow-up 7 ngày sau sự kiện tách biệt cho nhóm Đã tham dự và nhóm Vắng mặt.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế phễu nội dung Hội thảo / Webinar thu hút khách hàng tiềm năng'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
