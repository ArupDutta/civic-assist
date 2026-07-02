import type { ComplaintSummaryState } from "../types/chat";

interface Props {
    summary: ComplaintSummaryState;
}

function ComplaintSummary({
    summary
}: Props) {

    if (!summary.category && !summary.complaintId)
        return null;

    return (

        <div className="border-t border-slate-200 bg-white">

            <div className="mx-auto max-w-4xl px-4 py-2">

                <div className="rounded-2xl border border-slate-200 bg-slate-50 p-3 shadow-sm">

                    <h2 className="mb-2 text-base font-semibold text-slate-800">
                        Complaint Status
                    </h2>

                    <div className="grid grid-cols-2 gap-2 text-sm">

                        <div>
                            <p className="text-slate-500">Current Step</p>
                            <p className="font-medium">
                                {summary.currentStep}
                            </p>
                        </div>

                        <div>
                            <p className="text-slate-500">Category</p>
                            <p className="font-medium">
                                {summary.category}
                            </p>
                        </div>

                        <div>
                            <p className="text-slate-500">Complaint ID</p>
                            <p className="font-medium">
                                {summary.complaintId ?? "-"}
                            </p>
                        </div>

                        <div>
                            <p className="text-slate-500">Status</p>

                            <span
                                className={`inline-flex rounded-full px-2 py-0.5 text-xs font-semibold ${
                                    summary.completed
                                        ? "bg-green-100 text-green-700"
                                        : "bg-yellow-100 text-yellow-700"
                                }`}
                            >
                                {summary.completed
                                    ? "Completed"
                                    : "In Progress"}
                            </span>

                        </div>

                    </div>

                </div>

            </div>

        </div>

    );

}

export default ComplaintSummary;